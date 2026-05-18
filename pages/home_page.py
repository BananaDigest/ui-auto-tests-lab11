from pages.base_page import BasePage


class HomePage(BasePage):
    URL = "https://the-internet.herokuapp.com"

    def open(self):
        super().open(self.URL)

    def get_title(self):
        return self.driver.title
