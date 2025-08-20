import pytest
from pages.schedule_page import SchedulePage

@pytest.mark.parametrize("day", ["Sunday", "Monday", "Tuesday"])
def test_schedule_for_day(driver, base_url, day):
    schedule = SchedulePage(driver, base_url)
    schedule.open_schedule()
    content = schedule.view_day(day)
    assert content and "Show" in content  # Adjust assertion based on real content
