from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    LOGIN_BUTTON = (By.CSS_SELECTOR, ".login-btn")
    EMAIL_FIELD = (By.NAME, "email")
    PHONE_FIELD = (By.NAME, "phone")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, ".submit-login")

    def open_login(self):
        self.open()  # base URL
        self.find(self.LOGIN_BUTTON).click()

    def login_via_email(self, email):
        self.find(self.EMAIL_FIELD).send_keys(email)
        self.find(self.SUBMIT_BUTTON).click()
