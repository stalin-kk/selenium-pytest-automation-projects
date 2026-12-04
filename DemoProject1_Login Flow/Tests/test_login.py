from Pages.Login_page import LoginPage

def test_valid_login(driver):
    page = LoginPage(driver)
    page.load()
    page.login("standard_user","secret_sauce")
    assert "inventory.html" in driver.current_url

def test_invalid_login(driver):
    page = LoginPage(driver)
    page.load()
    page.login("standard_user","wrong_password")
    assert "Username and password do not match" in page.get_error_message()