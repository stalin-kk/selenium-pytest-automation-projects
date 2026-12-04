from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_add_cart_and_checkout(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user","secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack_to_cart()
    assert inventory.get_cart_count()=="1"
    inventory.open_cart()

    checkout = CheckoutPage(driver)
    checkout.start_checkout("Arun","Kumar","600001")
    confirmation = checkout.finish_order()
    assert "Thank you for your order!" in confirmation

