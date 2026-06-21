"""Login flow tests using the LoginPage object."""
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.helpers import wait_for_url_contains


@pytest.mark.login
@pytest.mark.smoke
def test_valid_login_lands_on_inventory(driver, base_url, credentials):
    LoginPage(driver, base_url).load().login(
        credentials["username"], credentials["password"]
    )
    wait_for_url_contains(driver, "inventory.html")
    inventory = InventoryPage(driver)
    assert inventory.title_text() == "Products"
    assert "inventory.html" in driver.current_url


@pytest.mark.login
def test_invalid_login_shows_error(driver, base_url):
    page = LoginPage(driver, base_url).load()
    page.login("locked_out_user", "wrong_password")
    error = page.error_text()
    assert "Epic sadface" in error
    assert "inventory.html" not in driver.current_url
