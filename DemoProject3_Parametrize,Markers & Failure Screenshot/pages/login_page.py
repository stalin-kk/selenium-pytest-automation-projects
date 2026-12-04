from selenium.webdriver.common.by import By
from pages.base_page import BasePage




class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR,"[data-test='error']")

    def load(self):
        self.open_url(self.URL)

    def login(self,username,password):
        self.type_text(self.USERNAME,username)
        self.type_text(self.PASSWORD,password)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)