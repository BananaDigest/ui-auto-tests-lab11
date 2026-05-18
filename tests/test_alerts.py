import allure

from pages.alerts_page import AlertsPage


@allure.title("JS alert can be accepted")
def test_js_alert(driver):
    page = AlertsPage(driver)

    page.open()
    page.click_alert()
    page.accept_alert()
    driver.save_screenshot("screenshots/fig06_alert_ok.png")

    assert "You successfully clicked an alert" in page.get_result_text()


@allure.title("JS confirm OK result is shown")
def test_js_confirm_ok(driver):
    page = AlertsPage(driver)

    page.open()
    page.click_confirm()
    page.accept_alert()
    driver.save_screenshot("screenshots/fig07_confirm_ok.png")

    assert "You clicked: Ok" in page.get_result_text()


@allure.title("JS confirm Cancel result is shown")
def test_js_confirm_cancel(driver):
    page = AlertsPage(driver)

    page.open()
    page.click_confirm()
    page.dismiss_alert()
    driver.save_screenshot("screenshots/fig08_confirm_cancel.png")

    assert "You clicked: Cancel" in page.get_result_text()


@allure.title("JS prompt displays entered text")
def test_js_prompt(driver):
    page = AlertsPage(driver)

    page.open()
    page.click_prompt()
    page.send_text_to_alert("Hello")
    driver.save_screenshot("screenshots/fig09_prompt_hello.png")

    assert "You entered: Hello" in page.get_result_text()
