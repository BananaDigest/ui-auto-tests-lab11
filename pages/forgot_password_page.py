from pathlib import Path

from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    URL = "https://the-internet.herokuapp.com/forgot_password"

    FORM = (By.ID, "forgot_password")
    EMAIL = (By.ID, "email")
    EMAIL_BY_NAME = (By.NAME, "email")
    SUBMIT = (By.ID, "form_submit")
    SUBMIT_BY_CSS = (By.CSS_SELECTOR, "button.radius")
    FOOTER = (By.ID, "page-footer")
    WRONG_FOOTER = (By.ID, "footer")

    def open(self):
        super().open(self.URL)

    def type_email(self, email):
        self.type(self.EMAIL, email)

    def submit(self):
        self.click(self.SUBMIT)

    def email_value_by_name(self):
        return self.find(self.EMAIL_BY_NAME).get_attribute("value")

    def submit_text_by_css(self):
        return self.get_text(self.SUBMIT_BY_CSS)

    def capture_success_screenshots(self, directory):
        output_dir = Path(directory)
        output_dir.mkdir(parents=True, exist_ok=True)

        screenshots = {
            "page": output_dir / "forgot_password_page.png",
            "email": output_dir / "forgot_password_email.png",
            "submit": output_dir / "forgot_password_submit.png",
            "footer": output_dir / "forgot_password_footer.png",
        }

        self.save_page_screenshot(screenshots["page"])
        self.save_element_screenshot(self.EMAIL, screenshots["email"])
        self.save_element_screenshot(self.SUBMIT, screenshots["submit"])
        self.save_element_screenshot(self.FOOTER, screenshots["footer"])

        return screenshots

    def capture_wrong_footer_locator_error(self, screenshot_path):
        try:
            self.driver.find_element(*self.WRONG_FOOTER)
        except NoSuchElementException as exc:
            Path(screenshot_path).parent.mkdir(parents=True, exist_ok=True)
            self.save_page_screenshot(screenshot_path)
            return str(exc)

        raise AssertionError("Wrong footer locator unexpectedly found")
