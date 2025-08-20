from pages.search_page import SearchPage

def test_search_found(driver, base_url):
    page = SearchPage(driver, base_url)
    page.open_search()
    page.search("test valid term")
    assert page.has_results()

def test_search_not_found(driver, base_url):
    page = SearchPage(driver, base_url)
    page.open_search()
    page.search("nonsense_term_123")
    assert page.not_found()
