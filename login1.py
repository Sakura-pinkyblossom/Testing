import pytest 
from selenium import webdriver 
from selenium.webdriver.common.by import By
import time

class TestLogin:
    def setup_method(self):
        self.driver = webdriver.Edge()
        self.driver.get("https://www.saucedemo.com/")
        self.driver.maximize_window()

    def teardown_method(self):
        self.driver.quit()

    @pytest.mark.parametrize("username, password, expected_message",
    [
        ("locked_out_user", "secret_sauce",
         "Epic sadface: Sorry, this user has been locked out."),

        ("standard_user", "pwd",
         "Epic sadface: Username and password do not match any user in this service"),
    ]
    )
    def test_invalid_login(self, username, password, expected_message):

    # Enter username
        self.driver.find_element(By.ID, "user-name").send_keys(username)

    # Enter password
        self.driver.find_element(By.ID, "password").send_keys(password)

    # Click Login
        self.driver.find_element(By.ID, "login-button").click()
        time.sleep(5)
    # Capture message
        actual_message = self.driver.find_element(By.XPATH, '//*[@id="login_button_container"]/div/form/div[3]/h3').text

        print(actual_message)
    # Verify
        assert actual_message == expected_message

        