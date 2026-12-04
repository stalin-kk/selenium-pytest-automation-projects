from datetime import datetime
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions


def pytest_addoption(parser):
    parser.addoption("--browser",action="store",default="chrome",help="Browser to run tests: chrome or edge",)
    parser.addoption("--headless",action="store",default="false",help="Run browser in headless mode: true or false",)

@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser").lower()
    headless_flag = request.config.getoption("--headless").lower() == "true"

    if browser_name == "edge":
        options = EdgeOptions()
        if headless_flag:
            options.add_argument("--headless=new")
        browser = webdriver.Edge(options=options)
    else:
        options = ChromeOptions()
        prefs = {"credentials_enable_service": False,"profile.password_manager_enabled": False,"profile.password_manager_leak_detection": False,}
        options.add_experimental_option("prefs", prefs)
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-save-password-bubble")
        options.add_argument("--disablefeatures=PasswordLeakDetection, SafetyCheck, PasswordManagerOnboarding")
        if headless_flag:
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
        browser = webdriver.Chrome(options=options)

    browser.maximize_window()
    yield browser
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver:
            Path("screenshots").mkdir(exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = Path("screenshots") / f"{item.name}_{timestamp}.png"
            web_driver.save_screenshot(str(screenshot_path))