from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver,timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        self.driver.get(url)

    def find(self,locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self,locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self,locator,text):
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self,locator):
        return self.find(locator).text.strip()