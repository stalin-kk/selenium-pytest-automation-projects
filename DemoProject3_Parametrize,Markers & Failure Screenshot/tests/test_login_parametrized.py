import pytest
from pages.login_page import LoginPage

@pytest.mark.smoke
@pytest.mark.parametrize("username,password,expected_url_part",[("standard_user", "secret_sauce", "inventory.html"),("visual_user", "secret_sauce", "inventory.html"),],)
def test_valid_users_login(driver, username, password, expected_url_part):
    page = LoginPage(driver)
    page.load()
    page.login(username, password)
    assert expected_url_part in driver.current_url

@pytest.mark.regression
def test_locked_out_user_shows_error(driver):
    page = LoginPage(driver)
    page.load()
    page.login("locked_out_user", "secret_sauce")
    assert "Sorry, this user has been locked out." in page.get_error_message()