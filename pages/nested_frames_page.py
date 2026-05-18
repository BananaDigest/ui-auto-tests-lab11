from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class NestedFramesPage(BasePage):
    URL = "https://the-internet.herokuapp.com/nested_frames"

    CONTENT = (By.TAG_NAME, "body")

    def open(self):
        super().open(self.URL)

    def switch_to_default(self):
        self.driver.switch_to.default_content()

    def switch_to_frame(self, frame_name):
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(frame_name))

    def switch_to_top(self):
        self.switch_to_frame("frame-top")

    def switch_to_left(self):
        self.switch_to_frame("frame-left")

    def switch_to_middle(self):
        self.switch_to_frame("frame-middle")

    def switch_to_right(self):
        self.switch_to_frame("frame-right")

    def switch_to_bottom(self):
        self.switch_to_frame("frame-bottom")

    def get_text(self, locator=None):
        if locator is not None:
            return super().get_text(locator)
        return self.find_visible(self.CONTENT).text.strip()

    def get_text_from_top_frame(self, frame_name):
        self.switch_to_default()
        self.switch_to_top()
        self.switch_to_frame(frame_name)
        return self.get_text()

    def get_text_from_frame(self, frame_name):
        if frame_name == "frame-bottom":
            return self.get_bottom_text()
        return self.get_text_from_top_frame(frame_name)

    def get_bottom_text(self):
        self.switch_to_default()
        self.switch_to_bottom()
        return self.get_text()
