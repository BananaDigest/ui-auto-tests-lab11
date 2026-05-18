import allure

from pages.home_page import HomePage


@allure.title("Home page title contains The Internet")
def test_open_home_page(driver):
    page = HomePage(driver)

    page.open()
    driver.save_screenshot("screenshots/fig02_home.png")

    assert "The Internet" in page.get_title()
