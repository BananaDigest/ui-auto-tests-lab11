from pathlib import Path

import allure

from pages.forgot_password_page import ForgotPasswordPage


@allure.title("Forgot password page supports stable locators and screenshots")
def test_forgot_password_locators_and_screenshots(driver):
    page = ForgotPasswordPage(driver)
    screenshot_dir = Path("screenshots") / "forgot_password"

    page.open()
    page.type_email("test@test.com")
    screenshots = page.capture_success_screenshots(screenshot_dir)
    driver.save_screenshot("screenshots/fig15_forgot_password_page.png")
    page.save_element_screenshot(page.EMAIL, "screenshots/fig16_email_element.png")

    for name, path in screenshots.items():
        allure.attach.file(
            str(path),
            name=f"forgot_password_{name}",
            attachment_type=allure.attachment_type.PNG,
        )

    assert page.email_value_by_name() == "test@test.com"
    assert "Retrieve password" in page.submit_text_by_css()
    assert all(path.exists() for path in screenshots.values())


@allure.title("Wrong forgot password footer locator is captured with screenshot")
def test_forgot_password_wrong_footer_locator_screenshot(driver):
    page = ForgotPasswordPage(driver)
    screenshot_path = Path("screenshots") / "forgot_password" / "wrong_footer_error.png"

    page.open()
    error_text = page.capture_wrong_footer_locator_error(screenshot_path)
    driver.save_screenshot("screenshots/fig17_wrong_footer_error.png")

    allure.attach.file(
        str(screenshot_path),
        name="wrong_footer_error",
        attachment_type=allure.attachment_type.PNG,
    )

    assert "footer" in error_text
    assert screenshot_path.exists()
