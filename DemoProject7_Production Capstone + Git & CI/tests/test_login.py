import os
from dotenv import load_dotenv
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.csv_reader import read_users_csv
from utils.logger import get_logger

load_dotenv()
logger = get_logger("test_login")
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")


@pytest.mark.smoke
def test_valid_login(driver):
    logger.info("Starting test_valid_login")
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)
    login_page.login(os.getenv("STANDARD_USER", "standard_user"),os.getenv("STANDARD_PASSWORD", "secret_sauce"),)
    inventory_page = InventoryPage(driver)
    assert "Products" in inventory_page.get_title()
    logger.info("Valid login verified successfully")

@pytest.mark.regression
@pytest.mark.parametrize("username,password,expected_result", read_users_csv())
def test_csv_login_scenarios(driver, username, password, expected_result):
    logger.info(f"Testing user='{username}' with expected='{expected_result}'")
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)
    login_page.login(username, password)

    if expected_result == "success":
        inventory_page = InventoryPage(driver)
        assert "Products" in inventory_page.get_title()

    else:
        assert login_page.get_error_message() != ""