import pytest
from pages.login_page import LoginPage

def test_login_via_email(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open_login()
    login_page.login_via_email("test@example.com")
    assert "Dashboard" in driver.title  # Update per actual behavior
