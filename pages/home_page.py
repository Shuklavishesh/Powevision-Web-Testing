from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    LIVE_SECTION = (By.ID, "live-tv")
    RECENTLY_ADDED = (By.ID, "recently-added")

    def open_home(self):
        self.open("/")

    def is_live_section_present(self):
        return self.find(self.LIVE_SECTION).is_displayed()

    def is_recently_added_present(self):
        return self.find(self.RECENTLY_ADDED).is_displayed()
