import allure
import pytest

from pages.login_page import LoginPage


@allure.title("Login shows expected flash message")
@pytest.mark.parametrize(
    "username,password,expected_text",
    [
        ("wrong", "wrong", "invalid"),
        ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ],
)
def test_login(driver, username, password, expected_text):
    page = LoginPage(driver)

    page.open()
    page.login(username, password)
    flash_text = page.get_flash_text()

    if "invalid" in expected_text:
        driver.save_screenshot("screenshots/fig03_login_fail.png")
    else:
        driver.save_screenshot("screenshots/fig04_login_ok.png")

    assert expected_text in flash_text
