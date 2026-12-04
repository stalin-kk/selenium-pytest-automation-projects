from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

BASE = "https://the-internet.herokuapp.com/"

def test_dropdown_selection(driver):
    driver.get(f"{BASE}/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_visible_text("Option 2")
    assert dropdown.first_selected_option.text == "Option 2"

def tset_javascript_alert(driver):
        driver.get(f"{BASE}/javascript_alerts")
        driver.find_element(By.ID, "//button[text()='Click for JS Confirm']").click()
        alert = driver.switch_to.alert
        alert.accept()
        assert driver.find_element(By.ID, "result").text == "You clicked: Ok"

def test_iframe_text(driver):
    driver.get(f"{BASE}/iframe")
    driver.switch_to.frame("mce_0_ifr")
    body_text = driver.find_element(By.ID, "tinymce").text
    assert "Your content goes here." in body_text
    driver.switch_to.default_content()

def test_multiple_windows(driver):
    driver.get(f"{BASE}/windows")
    parent = driver.current_window_handle
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    for handle in driver.window_handles:
        if handle != parent:
            driver.switch_to.window(handle)
            break
    assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"
    driver.close()
    driver.switch_to.window(parent)
