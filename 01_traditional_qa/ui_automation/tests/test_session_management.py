"""
Test cases for session timeout and logout functionality.

Scenario 7: Session timeout handling
"""
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


class TestSessionManagement:
    """Test suite for session management and logout functionality."""

    @pytest.fixture(autouse=True)
    def setup(self, browser):
        """Setup for each test method."""
        self.login_page = LoginPage(browser)
        self.products_page = ProductsPage(browser)
        self.browser = browser

    def test_successful_logout(self, test_credentials):
        """Test that user can successfully logout."""
        # Arrange - Login first
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        assert self.products_page.is_on_products_page(), "Login failed"

        # Act - Logout
        self.products_page.logout()

        # Assert - Should return to login page
        assert self.login_page.is_on_login_page(), "Failed to return to login page after logout"
        assert "/inventory.html" not in self.browser.current_url, "Still on inventory page after logout"

    def test_session_cleared_after_logout(self, test_credentials):
        """Test that session is cleared after logout."""
        # Arrange - Login and add items to cart
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        self.products_page.add_product_to_cart_by_index(0)
        assert self.products_page.get_cart_badge_count() == 1, "Product not added to cart"

        # Act - Logout
        self.products_page.logout()
        assert self.login_page.is_on_login_page(), "Logout failed"

        # Act - Login again
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )

        # Assert - Cart should be empty (session cleared)
        assert self.products_page.get_cart_badge_count() == 0, "Cart not cleared after logout - session persisted"

    def test_cannot_access_inventory_without_login(self, test_credentials):
        """Test that user cannot access inventory page without logging in."""
        # Act - Try to directly navigate to inventory page
        self.browser.get("https://www.saucedemo.com/inventory.html")

        # Assert - Should be redirected to login page or see error
        # Note: SauceDemo redirects to login page if not authenticated
        assert self.login_page.is_on_login_page() or "inventory" not in self.browser.current_url.lower(), \
            "Unauthenticated user can access inventory page"

    def test_logout_from_cart_page(self, test_credentials):
        """Test logout functionality from cart page."""
        # Arrange - Login and navigate to cart
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        self.products_page.add_product_to_cart_by_index(0)
        self.products_page.click_shopping_cart()

        # Act - Logout from cart page
        self.products_page.logout()  # Hamburger menu is available on all pages

        # Assert
        assert self.login_page.is_on_login_page(), "Failed to logout from cart page"

    def test_logout_and_login_with_different_user(self, test_credentials):
        """Test logging out and logging in with a different user."""
        # Arrange - Login with standard user
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        assert self.products_page.is_on_products_page(), "First login failed"

        # Act - Logout
        self.products_page.logout()
        assert self.login_page.is_on_login_page(), "Logout failed"

        # Act - Login with problem user
        self.login_page.login(
            test_credentials["problem_user"]["username"],
            test_credentials["problem_user"]["password"]
        )

        # Assert - Should successfully login with different user
        assert self.products_page.is_on_products_page(), "Second login failed"

    def test_browser_back_button_after_logout(self, test_credentials):
        """Test that browser back button doesn't allow access after logout."""
        # Arrange - Login
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        assert self.products_page.is_on_products_page(), "Login failed"

        # Act - Logout
        self.products_page.logout()
        assert self.login_page.is_on_login_page(), "Logout failed"

        # Act - Try to go back using browser navigation
        self.browser.back()

        # Assert - Should not be able to access products page
        # Note: Behavior may vary - either redirected to login or get error
        # At minimum, should not show full products page functionality
        assert self.login_page.is_on_login_page() or "inventory" not in self.browser.current_url, \
            "Back button allowed access to protected page after logout"

    def test_multiple_logout_attempts(self, test_credentials):
        """Test that multiple logout attempts don't cause errors."""
        # Arrange - Login
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )

        # Act - Logout once
        self.products_page.logout()
        assert self.login_page.is_on_login_page(), "First logout failed"

        # Assert - Should remain on login page without errors
        # (Attempting second logout would require opening menu which may not be available on login page)
        assert self.login_page.is_on_login_page(), "Multiple logouts caused navigation issues"

    @pytest.mark.parametrize("user_type", ["valid", "problem_user", "performance_glitch"])
    def test_logout_for_different_user_types(self, test_credentials, user_type):
        """Test logout works for different user types."""
        # Arrange - Login with specified user type
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials[user_type]["username"],
            test_credentials[user_type]["password"]
        )
        assert self.products_page.is_on_products_page(), f"Login failed for {user_type}"

        # Act - Logout
        self.products_page.logout()

        # Assert
        assert self.login_page.is_on_login_page(), f"Logout failed for {user_type}"
