# tests/test_home_sections.py

import pytest
from pages.home_page import HomePage

class TestHomeSections:

    @pytest.fixture(autouse=True)
    def setup(self, driver, base_url):
        self.home = HomePage(driver, base_url)
        self.home.open_home()

    def test_live_tv_section_visible(self):
        assert self.home.is_live_section_present(), "Live TV section is not visible"

    def test_recently_added_section_visible(self):
        assert self.home.is_recently_added_present(), "Recently Added section is not visible"

    # Add more checks for other sections if implemented, for example:

    def test_tv_programs_section_visible(self):
        assert self.home.is_programs_section_present(), "Programs section is not visible"

    def test_worship_albums_section_visible(self):
        assert self.home.is_worship_albums_section_present(), "Worship/Albums section is not visible"

    def test_charity_section_visible(self):
        assert self.home.is_charity_section_present(), "Charity section is not visible"

    def test_bible_teaching_section_visible(self):
        assert self.home.is_bible_teaching_section_present(), "Bible Teaching section is not visible"
