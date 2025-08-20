from selenium.webdriver.common.by import By
from .base_page import BasePage

class SearchPage(BasePage):
    SEARCH_ICON = (By.CSS_SELECTOR, ".search-icon")
    SEARCH_INPUT = (By.CSS_SELECTOR, ".search-input")
    SEARCH_BUTTON = (By.CSS_SELECTOR, ".search-button")
    RESULT_LIST = (By.CSS_SELECTOR, ".search-results")
    NOT_FOUND_MSG = (By.CSS_SELECTOR, ".not-found")

    def open_search(self):
        self.open("/")
        self.find(self.SEARCH_ICON).click()

    def search(self, keyword):
        self.find(self.SEARCH_INPUT).send_keys(keyword)
        self.find(self.SEARCH_BUTTON).click()

    def has_results(self):
        return len(self.driver.find_elements(*self.RESULT_LIST)) > 0

    def not_found(self):
        return self.find(self.NOT_FOUND_MSG).is_displayed()
