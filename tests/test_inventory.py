"""Inventory and cart tests."""
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.helpers import wait_for_url_contains


@pytest.fixture
def logged_in(driver, base_url, credentials):
    LoginPage(driver, base_url).load().login(
        credentials["username"], credentials["password"]
    )
    wait_for_url_contains(driver, "inventory.html")
    return InventoryPage(driver)


@pytest.mark.regression
def test_inventory_lists_six_products(logged_in):
    assert logged_in.item_count() == 6


@pytest.mark.regression
def test_add_to_cart_updates_badge(logged_in):
    logged_in.add_backpack()
    assert logged_in.cart_count() == "1"
