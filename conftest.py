"""Shared pytest fixtures: WebDriver lifecycle + config."""
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = os.environ.get("BASE_URL", "https://www.saucedemo.com")
API_BASE_URL = os.environ.get("API_BASE_URL", "https://reqres.in/api")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def api_base_url():
    return API_BASE_URL


@pytest.fixture
def driver():
    """Provision a headless Chrome WebDriver for each test."""
    options = Options()
    if os.environ.get("HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,900")

    service = Service(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service, options=options)
    drv.implicitly_wait(5)
    yield drv
    drv.quit()


@pytest.fixture
def credentials():
    return {
        "username": os.environ.get("TEST_USER_EMAIL", "standard_user"),
        "password": os.environ.get("TEST_USER_PASSWORD", "secret_sauce"),
    }
