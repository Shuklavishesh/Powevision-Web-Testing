from selenium.webdriver.common.by import By
from .base_page import BasePage

class PrayerPage(BasePage):
    NAME_FIELD = (By.NAME, "name")
    EMAIL_FIELD = (By.NAME, "email")
    MOBILE_FIELD = (By.NAME, "mobile")
    ADDRESS_FIELD = (By.NAME, "address")
    COUNTRY_DROPDOWN = (By.NAME, "country")
    MESSAGE_FIELD = (By.NAME, "message")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, ".submit-prayer")

    def open_prayer(self):
        self.open("/prayer")

    def submit_request(self, name, email, mobile, address, country, message):
        self.find(self.NAME_FIELD).send_keys(name)
        self.find(self.EMAIL_FIELD).send_keys(email)
        self.find(self.MOBILE_FIELD).send_keys(mobile)
        self.find(self.ADDRESS_FIELD).send_keys(address)
        self.find(self.COUNTRY_DROPDOWN).send_keys(country)
        self.find(self.MESSAGE_FIELD).send_keys(message)
        self.find(self.SUBMIT_BUTTON).click()
