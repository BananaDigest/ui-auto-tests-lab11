import allure

from pages.checkboxes_page import CheckboxesPage


@allure.title("All checkboxes can be selected")
def test_select_all_checkboxes(driver):
    page = CheckboxesPage(driver)

    page.open()
    page.select_all()
    driver.save_screenshot("screenshots/fig05_checkboxes.png")

    assert page.all_selected()
