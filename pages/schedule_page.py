from selenium.webdriver.common.by import By
from .base_page import BasePage

class SchedulePage(BasePage):
    DAY_TAB = lambda day: (By.XPATH, f"//button[text()='{day}']")
    SCHEDULE_CONTENT = (By.CSS_SELECTOR, ".schedule-content")

    def open_schedule(self):
        self.open("/schedule")

    def view_day(self, day):
        self.find(self.DAY_TAB(day)).click()
        return self.find(self.SCHEDULE_CONTENT).text
