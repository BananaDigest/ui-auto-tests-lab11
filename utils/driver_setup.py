import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def build_chrome_options():
    options = Options()

    headless = os.getenv("SELENIUM_HEADLESS", "true").lower()
    if headless not in {"0", "false", "no"}:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")

    return options


def get_driver():
    driver = webdriver.Chrome(options=build_chrome_options())
    driver.set_window_size(1920, 1080)
    return driver
