from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class WindowsPage(BasePage):
    URL = "https://the-internet.herokuapp.com/windows"

    CLICK_HERE = (By.LINK_TEXT, "Click Here")
    HEADER = (By.TAG_NAME, "h3")

    def open(self):
        super().open(self.URL)
        self.original_window = self.driver.current_window_handle

    def get_current_window(self):
        return self.driver.current_window_handle

    def click_here(self):
        self.click(self.CLICK_HERE)

    def is_click_here_available(self):
        return self.find_visible(self.CLICK_HERE).is_enabled()

    def open_new_window(self):
        original_window = self.get_current_window()
        old_windows = self.driver.window_handles

        self.click_here()

        self.wait.until(EC.new_window_is_opened(old_windows))

        new_windows = set(self.driver.window_handles) - set(old_windows)
        new_window = next(iter(new_windows))

        self.driver.switch_to.window(new_window)
        return new_window

    def switch_to_new_window(self):
        return self.open_new_window()

    def open_new_window_after_fast_click(self):
        self.click_here()
        self.wait.until(EC.number_of_windows_to_be(2))
        new_windows = [
            window for window in self.driver.window_handles
            if window != self.original_window
        ]
        new_window = next(iter(new_windows))
        self.driver.switch_to.window(new_window)
        return new_window

    def switch_to_window(self, window):
        self.driver.switch_to.window(window)

    def close_current_window(self):
        self.driver.close()

    def close_current_window_and_return_to_original(self):
        self.close_current_window()
        self.switch_to_window(self.original_window)

    def get_header_text(self):
        return self.get_text(self.HEADER)

    def wait_for_number_of_windows(self, count):
        self.wait.until(EC.number_of_windows_to_be(count))

    def open_two_new_windows(self):
        self.click_here()
        self.wait_for_number_of_windows(2)
        self.switch_to_window(self.original_window)
        self.click_here()
        self.wait_for_number_of_windows(3)

    def get_headers_by_window_role(self):
        headers = {"original": None, "new": []}

        for window in self.driver.window_handles:
            self.switch_to_window(window)
            if window == self.original_window:
                headers["original"] = self.get_header_text()
            else:
                headers["new"].append(self.get_header_text())

        return headers
