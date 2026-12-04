import os
from dotenv import load_dotenv
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from utils.logger import get_logger

load_dotenv()
logger = get_logger("test_order_flow")
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")

@pytest.mark.smoke
def test_end_to_end_order(driver):
    logger.info("Starting test_end_to_end_order")
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)
    login_page.login(os.getenv("STANDARD_USER", "standard_user"),os.getenv("STANDARD_PASSWORD", "secret_sauce"),)

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_count() == "1"
    inventory_page.go_to_cart()

    checkout_page = CheckoutPage(driver)
    checkout_page.start_checkout("Arun", "Kumar", "612001")
    confirmation_text = checkout_page.finish_order()
    assert "Thank you for your order!" in confirmation_text
    logger.info("Order completed successfully")