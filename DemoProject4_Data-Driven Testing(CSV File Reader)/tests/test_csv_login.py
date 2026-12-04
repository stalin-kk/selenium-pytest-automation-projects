import pytest
from pages.login_page import LoginPage
from utils.csv_reader import read_login_data

@pytest.mark.parametrize("username,password,expected", read_login_data())
def test_login_from_csv(driver, username, password, expected):
    page = LoginPage(driver)
    page.load()
    page.login(username, password)
    if expected == "success":
        assert "inventory.html" in driver.current_url
    elif expected == "locked":
        assert "locked out" in page.get_error_message()
    else:
        assert "do not match" in page.get_error_message()