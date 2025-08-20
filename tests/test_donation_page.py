from pages.donation_page import DonationPage

def test_donation_qr_visible(driver, base_url):
    donation = DonationPage(driver, base_url)
    donation.open_donation()
    assert donation.is_qr_visible()
