import pytest
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="chrome or edge")

@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser").lower()
    if browser_name == "edge":
        browser = webdriver.Edge()
    else:
        browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()