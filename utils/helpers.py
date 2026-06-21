"""Small reusable helpers."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def wait_for_url_contains(driver, fragment, timeout=10):
    WebDriverWait(driver, timeout).until(EC.url_contains(fragment))
    return driver.current_url


def wait_visible(driver, locator, timeout=10):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )
