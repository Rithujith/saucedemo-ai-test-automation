"""
Test cases for error message validation.

Scenario 6: Validate error messages
"""
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestErrorMessages:
    """Test suite for error message validation."""

    def test_login_error_message_invalid_credentials(self, browser):
        """Test error message for invalid login credentials."""
        # Arrange
        login_page = LoginPage(browser)
        login_page.navigate_to_login_page()

        # Act
        login_page.login("invalid_user", "wrong_password")

        # Assert
        assert login_page.is_error_message_displayed(), "Error message not displayed"
        error_text = login_page.get_error_message()
        assert "Epic sadface:" in error_text, "Error message format incorrect"
        assert "Username and password do not match" in error_text, "Incorrect error message text"

    def test_login_error_message_empty_username(self, browser):
        """Test error message when username is empty."""
        # Arrange
        login_page = LoginPage(browser)
        login_page.navigate_to_login_page()

        # Act
        login_page.login("", "secret_sauce")

        # Assert
        assert login_page.is_error_message_displayed(), "Error message not displayed"
        error_text = login_page.get_error_message()
        assert "Username is required" in error_text, "Incorrect error message for empty username"

    def test_login_error_message_empty_password(self, browser):
        """Test error message when password is empty."""
        # Arrange
        login_page = LoginPage(browser)
        login_page.navigate_to_login_page()

        # Act
        login_page.login("standard_user", "")

        # Assert
        assert login_page.is_error_message_displayed(), "Error message not displayed"
        error_text = login_page.get_error_message()
        assert "Password is required" in error_text, "Incorrect error message for empty password"

    def test_login_error_message_locked_out_user(self, browser, test_credentials):
        """Test error message for locked out user."""
        # Arrange
        login_page = LoginPage(browser)
        login_page.navigate_to_login_page()

        # Act
        login_page.login(
            test_credentials["locked_out"]["username"],
            test_credentials["locked_out"]["password"]
        )

        # Assert
        assert login_page.is_error_message_displayed(), "Error message not displayed"
        error_text = login_page.get_error_message()
        assert "Sorry, this user has been locked out" in error_text, "Incorrect error message for locked user"

    def test_checkout_error_message_empty_first_name(self, browser, test_credentials):
        """Test error message when first name is empty in checkout."""
        # Arrange
        login_page = LoginPage(browser)
        products_page = ProductsPage(browser)
        cart_page = CartPage(browser)
        checkout_page = CheckoutPage(browser)

        login_page.navigate_to_login_page()
        login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        products_page.add_product_to_cart_by_index(0)
        products_page.click_shopping_cart()
        cart_page.click_checkout()

        # Act - Submit with empty first name
        checkout_page.enter_first_name("")
        checkout_page.enter_last_name("Doe")
        checkout_page.enter_postal_code("12345")
        checkout_page.click_continue()

        # Assert
        assert checkout_page.is_error_message_displayed(), "Error message not displayed"
        error_text = checkout_page.get_error_message()
        assert "First Name is required" in error_text, "Incorrect error message for empty first name"

    def test_checkout_error_message_empty_last_name(self, browser, test_credentials):
        """Test error message when last name is empty in checkout."""
        # Arrange
        login_page = LoginPage(browser)
        products_page = ProductsPage(browser)
        cart_page = CartPage(browser)
        checkout_page = CheckoutPage(browser)

        login_page.navigate_to_login_page()
        login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        products_page.add_product_to_cart_by_index(0)
        products_page.click_shopping_cart()
        cart_page.click_checkout()

        # Act - Submit with empty last name
        checkout_page.enter_first_name("John")
        checkout_page.enter_last_name("")
        checkout_page.enter_postal_code("12345")
        checkout_page.click_continue()

        # Assert
        assert checkout_page.is_error_message_displayed(), "Error message not displayed"
        error_text = checkout_page.get_error_message()
        assert "Last Name is required" in error_text, "Incorrect error message for empty last name"

    def test_checkout_error_message_empty_postal_code(self, browser, test_credentials):
        """Test error message when postal code is empty in checkout."""
        # Arrange
        login_page = LoginPage(browser)
        products_page = ProductsPage(browser)
        cart_page = CartPage(browser)
        checkout_page = CheckoutPage(browser)

        login_page.navigate_to_login_page()
        login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        products_page.add_product_to_cart_by_index(0)
        products_page.click_shopping_cart()
        cart_page.click_checkout()

        # Act - Submit with empty postal code
        checkout_page.enter_first_name("John")
        checkout_page.enter_last_name("Doe")
        checkout_page.enter_postal_code("")
        checkout_page.click_continue()

        # Assert
        assert checkout_page.is_error_message_displayed(), "Error message not displayed"
        error_text = checkout_page.get_error_message()
        assert "Postal Code is required" in error_text, "Incorrect error message for empty postal code"

    @pytest.mark.parametrize("field,value,expected_error", [
        ("first_name", "", "First Name is required"),
        ("last_name", "", "Last Name is required"),
        ("postal_code", "", "Postal Code is required")
    ])
    def test_checkout_error_messages_parameterized(self, browser, test_credentials, field, value, expected_error):
        """Test checkout error messages using parameterization."""
        # Arrange
        login_page = LoginPage(browser)
        products_page = ProductsPage(browser)
        cart_page = CartPage(browser)
        checkout_page = CheckoutPage(browser)

        login_page.navigate_to_login_page()
        login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        products_page.add_product_to_cart_by_index(0)
        products_page.click_shopping_cart()
        cart_page.click_checkout()

        # Act - Fill form with one empty field
        checkout_info = {
            "first_name": "John",
            "last_name": "Doe",
            "postal_code": "12345"
        }
        checkout_info[field] = value

        checkout_page.enter_first_name(checkout_info["first_name"])
        checkout_page.enter_last_name(checkout_info["last_name"])
        checkout_page.enter_postal_code(checkout_info["postal_code"])
        checkout_page.click_continue()

        # Assert
        assert checkout_page.is_error_message_displayed(), f"Error message not displayed for empty {field}"
        error_text = checkout_page.get_error_message()
        assert expected_error in error_text, f"Incorrect error message for empty {field}"
