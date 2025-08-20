from pages.prayer_page import PrayerPage

def test_prayer_submission(driver, base_url):
    prayer = PrayerPage(driver, base_url)
    prayer.open_prayer()
    prayer.submit_request("John Doe", "john@example.com", "1234567890", "123 Street", "India", "Test prayer message")
    # Replace below with actual success indicator
    assert "Thank you" in driver.page_source or "request received" in driver.page_source
