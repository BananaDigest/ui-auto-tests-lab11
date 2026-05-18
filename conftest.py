import allure
import pytest

from utils.driver_setup import get_driver


@pytest.fixture
def driver():
    browser = get_driver()
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            try:
                screenshot = driver.get_screenshot_as_png()
                allure.attach(
                    screenshot,
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as exc:
                allure.attach(
                    str(exc),
                    name="screenshot_capture_error",
                    attachment_type=allure.attachment_type.TEXT,
                )
