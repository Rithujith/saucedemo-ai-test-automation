"""
Test cases for login functionality.

Scenario 1: Login with valid/invalid credentials
"""
import pytest
import json
import os
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


class TestLogin:
    """Test suite for login functionality."""

    @pytest.fixture(autouse=True)
    def setup(self, browser):
        """Setup for each test method."""
        self.login_page = LoginPage(browser)
        self.products_page = ProductsPage(browser)
        self.login_page.navigate_to_login_page()

    def test_successful_login_standard_user(self, test_credentials):
        """Test successful login with standard user credentials."""
        # Arrange
        username = test_credentials["valid"]["username"]
        password = test_credentials["valid"]["password"]

        # Act
        self.login_page.login(username, password)

        # Assert
        assert self.products_page.is_on_products_page(), "Failed to navigate to products page after login"
        assert self.products_page.get_page_title() == "Products", "Incorrect page title"
        assert self.products_page.get_product_count() == 6, "Incorrect number of products displayed"

    def test_login_with_invalid_username(self):
        """Test login with invalid username."""
        # Arrange
        username = "invalid_user"
        password = "secret_sauce"

        # Act
        self.login_page.login(username, password)

        # Assert
        assert self.login_page.is_error_message_displayed(), "Error message not displayed"
        error_message = self.login_page.get_error_message()
        assert "Username and password do not match" in error_message, f"Unexpected error message: {error_message}"
        assert self.login_page.is_on_login_page(), "User should remain on login page"

    def test_login_with_invalid_password(self, test_credentials):
        """Test login with valid username but invalid password."""
        # Arrange
        username = test_credentials["valid"]["username"]
        password = "wrong_password"

        # Act
        self.login_page.login(username, password)

        # Assert
        assert self.login_page.is_error_message_displayed(), "Error message not displayed"
        error_message = self.login_page.get_error_message()
        assert "Username and password do not match" in error_message, f"Unexpected error message: {error_message}"

    def test_login_with_empty_username(self):
        """Test login with empty username field."""
        # Arrange
        username = ""
        password = "secret_sauce"

        # Act
        self.login_page.login(username, password)

        # Assert
        assert self.login_page.is_error_message_displayed(), "Error message not displayed"
        error_message = self.login_page.get_error_message()
        assert "Username is required" in error_message, f"Unexpected error message: {error_message}"

    def test_login_with_empty_password(self, test_credentials):
        """Test login with empty password field."""
        # Arrange
        username = test_credentials["valid"]["username"]
        password = ""

        # Act
        self.login_page.login(username, password)

        # Assert
        assert self.login_page.is_error_message_displayed(), "Error message not displayed"
        error_message = self.login_page.get_error_message()
        assert "Password is required" in error_message, f"Unexpected error message: {error_message}"

    def test_login_with_locked_out_user(self, test_credentials):
        """Test login with locked out user account."""
        # Arrange
        username = test_credentials["locked_out"]["username"]
        password = test_credentials["locked_out"]["password"]

        # Act
        self.login_page.login(username, password)

        # Assert
        assert self.login_page.is_error_message_displayed(), "Error message not displayed"
        error_message = self.login_page.get_error_message()
        assert "Sorry, this user has been locked out" in error_message, f"Unexpected error message: {error_message}"

    @pytest.mark.parametrize("user_type", ["valid", "problem_user", "performance_glitch"])
    def test_login_multiple_valid_users(self, test_credentials, user_type):
        """Test login with multiple valid user types using parameterization."""
        # Arrange
        username = test_credentials[user_type]["username"]
        password = test_credentials[user_type]["password"]

        # Act
        self.login_page.login(username, password)

        # Assert
        assert self.products_page.is_on_products_page(), f"Failed to login with {user_type}"
        assert self.products_page.get_page_title() == "Products", "Incorrect page title"
