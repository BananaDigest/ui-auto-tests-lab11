import allure
import pytest

from pages.windows_page import WindowsPage


@allure.title("New window opens and contains expected header")
def test_open_new_window(driver):
    page = WindowsPage(driver)

    page.open()
    page.switch_to_new_window()
    driver.save_screenshot("screenshots/fig13_new_window.png")

    assert page.get_header_text() == "New Window"


@allure.title("New window can be closed and original window remains usable")
def test_close_new_window_and_return(driver):
    page = WindowsPage(driver)

    page.open()
    page.switch_to_new_window()
    page.close_current_window_and_return_to_original()
    driver.save_screenshot("screenshots/fig14_original_window.png")

    assert page.is_click_here_available()

    page.switch_to_new_window()
    assert page.get_header_text() == "New Window"


@allure.title("Window creation is stable with explicit wait")
@pytest.mark.flaky(reruns=2, reruns_delay=1)
def test_open_new_window_with_explicit_wait_after_fast_click(driver):
    page = WindowsPage(driver)

    page.open()
    page.open_new_window_after_fast_click()

    assert page.get_header_text() == "New Window"


@allure.title("Two new windows and original window have expected headers")
def test_open_two_windows(driver):
    page = WindowsPage(driver)

    page.open()
    page.open_two_new_windows()

    assert page.get_headers_by_window_role() == {
        "original": "Opening a new window",
        "new": ["New Window", "New Window"],
    }
