import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    driver=webdriver.Edge(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def base_url():
    return "https://www.saucedemo.com/"