"""
Login Page Object Model for SauceDemo application.
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object Model for Login Page."""

    # URL
    URL = "https://www.saucedemo.com/"

    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    ERROR_BUTTON = (By.CSS_SELECTOR, "button.error-button")

    def __init__(self, driver):
        """
        Initialize LoginPage.

        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def navigate_to_login_page(self):
        """Navigate to SauceDemo login page."""
        self.driver.get(self.URL)
        self.logger.info(f"Navigated to: {self.URL}")

    def enter_username(self, username):
        """
        Enter username in username field.

        Args:
            username: Username string
        """
        self.send_keys(self.USERNAME_INPUT, username)
        self.logger.info(f"Entered username: {username}")

    def enter_password(self, password):
        """
        Enter password in password field.

        Args:
            password: Password string
        """
        self.send_keys(self.PASSWORD_INPUT, password)
        self.logger.info("Entered password")

    def click_login_button(self):
        """Click login button."""
        self.click(self.LOGIN_BUTTON)
        self.logger.info("Clicked login button")

    def login(self, username, password):
        """
        Perform complete login action.

        Args:
            username: Username string
            password: Password string
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        self.logger.info(f"Attempted login with username: {username}")

    def get_error_message(self):
        """
        Get error message text if present.

        Returns:
            Error message text or empty string if not present
        """
        if self.is_element_visible(self.ERROR_MESSAGE, timeout=3):
            return self.get_text(self.ERROR_MESSAGE)
        return ""

    def is_error_message_displayed(self):
        """
        Check if error message is displayed.

        Returns:
            Boolean indicating if error is displayed
        """
        return self.is_element_visible(self.ERROR_MESSAGE, timeout=3)

    def close_error_message(self):
        """Close error message by clicking X button."""
        if self.is_element_visible(self.ERROR_BUTTON, timeout=3):
            self.click(self.ERROR_BUTTON)
            self.logger.info("Closed error message")

    def is_on_login_page(self):
        """
        Verify user is on login page.

        Returns:
            Boolean indicating if on login page
        """
        return self.is_element_visible(self.LOGIN_BUTTON)
