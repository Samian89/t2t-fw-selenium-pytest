"""Plain-named smoke check (not auto-collected by default naming)."""
import pytest
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_page_renders(driver, base_url):
    LoginPage(driver, base_url).load()
    assert driver.find_element(*LoginPage.LOGIN_BTN).is_displayed()
    assert driver.title != ""
