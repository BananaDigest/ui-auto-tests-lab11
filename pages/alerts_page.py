from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class AlertsPage(BasePage):
    URL = "https://the-internet.herokuapp.com/javascript_alerts"

    ALERT_BUTTON = (By.CSS_SELECTOR, "button[onclick='jsAlert()']")
    CONFIRM_BUTTON = (By.CSS_SELECTOR, "button[onclick='jsConfirm()']")
    PROMPT_BUTTON = (By.CSS_SELECTOR, "button[onclick='jsPrompt()']")
    RESULT = (By.ID, "result")

    def open(self):
        super().open(self.URL)

    def click_alert(self):
        self.click(self.ALERT_BUTTON)

    def click_confirm(self):
        self.click(self.CONFIRM_BUTTON)

    def click_prompt(self):
        self.click(self.PROMPT_BUTTON)

    def wait_for_alert(self):
        return self.wait.until(EC.alert_is_present())

    def accept(self):
        self.wait_for_alert().accept()

    def accept_alert(self):
        self.accept()

    def dismiss(self):
        self.wait_for_alert().dismiss()

    def dismiss_alert(self):
        self.dismiss()

    def send_text_to_alert(self, text):
        alert = self.wait_for_alert()
        alert.send_keys(text)
        alert.accept()

    def get_result_text(self):
        return self.get_text(self.RESULT)
