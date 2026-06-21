"""Page object for the inventory / products screen."""
from selenium.webdriver.common.by import By


class InventoryPage:
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver

    def title_text(self):
        return self.driver.find_element(*self.TITLE).text

    def item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def add_backpack(self):
        self.driver.find_element(*self.ADD_BACKPACK).click()
        return self

    def cart_count(self):
        return self.driver.find_element(*self.CART_BADGE).text
