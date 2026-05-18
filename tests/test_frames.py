import allure
import pytest

from pages.nested_frames_page import NestedFramesPage


@allure.title("Middle nested frame contains MIDDLE")
def test_middle_frame_text(driver):
    page = NestedFramesPage(driver)

    page.open()
    page.switch_to_top()
    page.switch_to_frame("frame-middle")
    text = page.get_text()

    assert text == "MIDDLE"


@allure.title("Nested top frame contains expected text")
@pytest.mark.parametrize(
    "frame_name,expected_text",
    [
        ("frame-left", "LEFT"),
        ("frame-middle", "MIDDLE"),
        ("frame-right", "RIGHT"),
    ],
)
def test_top_frame_text(driver, frame_name, expected_text):
    page = NestedFramesPage(driver)

    page.open()

    assert page.get_text_from_frame(frame_name) == expected_text


@allure.title("Bottom frame contains BOTTOM")
def test_bottom_frame(driver):
    page = NestedFramesPage(driver)

    page.open()
    text = page.get_bottom_text()
    page.switch_to_default()
    driver.save_screenshot("screenshots/fig12_frame_bottom.png")

    assert text == "BOTTOM"


@allure.title("Wrong frame context gives wrong text; fix via default_content restores correct text")
def test_frame_context_error_and_fix(driver):
    page = NestedFramesPage(driver)

    page.open()

    # Navigate to frame-middle — wrong context for reading LEFT
    page.switch_to_top()
    page.switch_to_middle()
    text_in_wrong_context = page.get_text()
    page.switch_to_default()
    driver.save_screenshot("screenshots/fig10_frame_middle_context.png")
    # In frame-middle context the body text is MIDDLE, not LEFT
    assert text_in_wrong_context != "LEFT", (
        f"Expected context error: text should not be 'LEFT' in frame-middle, got '{text_in_wrong_context}'"
    )

    # Fix: reset to default content, then navigate to frame-left correctly
    text_after_fix = page.get_text_from_frame("frame-left")
    page.switch_to_default()
    driver.save_screenshot("screenshots/fig11_frame_left_fixed.png")
    assert text_after_fix == "LEFT"
