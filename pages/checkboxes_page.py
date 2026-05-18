from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckboxesPage(BasePage):
    URL = "https://the-internet.herokuapp.com/checkboxes"

    CHECKBOXES = (By.CSS_SELECTOR, "input[type='checkbox']")

    def open(self):
        super().open(self.URL)

    def get_checkboxes(self):
        return self.find_all(self.CHECKBOXES)

    def select_all(self):
        for checkbox in self.get_checkboxes():
            if not checkbox.is_selected():
                checkbox.click()

    def all_selected(self):
        return all(checkbox.is_selected() for checkbox in self.get_checkboxes())
