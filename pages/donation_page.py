from selenium.webdriver.common.by import By
from .base_page import BasePage

class DonationPage(BasePage):
    DONATION_SECTION = (By.ID, "donation")
    QR_IMAGE = (By.CSS_SELECTOR, ".donation-qr")
    
    def open_donation(self):
        self.open("/donation")

    def is_qr_visible(self):
        return self.find(self.QR_IMAGE).is_displayed()
