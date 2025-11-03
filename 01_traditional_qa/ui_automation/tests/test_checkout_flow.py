"""
Test cases for complete checkout flow.

Scenario 5: Complete checkout flow
"""
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_complete_page import CheckoutCompletePage


class TestCheckoutFlow:
    """Test suite for complete checkout workflow."""

    @pytest.fixture(autouse=True)
    def setup(self, browser, test_credentials):
        """Setup - login before each test."""
        self.login_page = LoginPage(browser)
        self.products_page = ProductsPage(browser)
        self.cart_page = CartPage(browser)
        self.checkout_page = CheckoutPage(browser)
        self.checkout_overview_page = CheckoutOverviewPage(browser)
        self.checkout_complete_page = CheckoutCompletePage(browser)

        # Login with standard user
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        assert self.products_page.is_on_products_page(), "Login failed"

    def test_complete_checkout_flow_single_item(self, test_checkout_info):
        """Test complete checkout flow with a single item."""
        # Arrange
        product = "Sauce Labs Backpack"

        # Act - Add product to cart
        self.products_page.add_product_to_cart_by_name(product)
        assert self.products_page.get_cart_badge_count() == 1, "Product not added to cart"

        # Act - Navigate to cart
        self.products_page.click_shopping_cart()
        assert self.cart_page.is_on_cart_page(), "Failed to navigate to cart"

        # Act - Click checkout
        self.cart_page.click_checkout()
        assert self.checkout_page.is_on_checkout_page(), "Failed to navigate to checkout"

        # Act - Fill checkout information
        self.checkout_page.complete_checkout_information(
            test_checkout_info["first_name"],
            test_checkout_info["last_name"],
            test_checkout_info["postal_code"]
        )
        assert self.checkout_overview_page.is_on_checkout_overview_page(), "Failed to reach checkout overview"

        # Assert - Verify checkout overview
        assert self.checkout_overview_page.get_page_title() == "Checkout: Overview", "Incorrect page title"
        assert product in self.checkout_overview_page.get_cart_item_names(), "Product not in order summary"

        # Act - Complete order
        self.checkout_overview_page.click_finish()
        assert self.checkout_complete_page.is_on_checkout_complete_page(), "Failed to complete order"

        # Assert - Verify order confirmation
        assert self.checkout_complete_page.is_order_confirmed(), "Order not confirmed"
        assert "Thank you for your order" in self.checkout_complete_page.get_complete_header(), "Confirmation message not displayed"
        assert self.checkout_complete_page.is_success_icon_displayed(), "Success icon not displayed"

    def test_complete_checkout_flow_multiple_items(self, test_checkout_info):
        """Test complete checkout flow with multiple items."""
        # Arrange
        products = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Onesie"]

        # Act - Add products to cart
        for product in products:
            self.products_page.add_product_to_cart_by_name(product)
        assert self.products_page.get_cart_badge_count() == 3, "Not all products added"

        # Act - Navigate to cart and checkout
        self.products_page.click_shopping_cart()
        self.cart_page.click_checkout()

        # Act - Complete checkout
        self.checkout_page.complete_checkout_information(
            test_checkout_info["first_name"],
            test_checkout_info["last_name"],
            test_checkout_info["postal_code"]
        )

        # Assert - Verify all products in order summary
        order_items = self.checkout_overview_page.get_cart_item_names()
        assert len(order_items) == 3, "Not all products in order summary"
        for product in products:
            assert product in order_items, f"{product} not in order summary"

        # Act - Complete order
        self.checkout_overview_page.click_finish()

        # Assert
        assert self.checkout_complete_page.is_order_confirmed(), "Order not confirmed"

    def test_price_calculation_in_checkout_overview(self, test_checkout_info):
        """Test that prices are calculated correctly in checkout overview."""
        # Arrange
        self.products_page.add_product_to_cart_by_name("Sauce Labs Backpack")  # $29.99

        # Act
        self.products_page.click_shopping_cart()
        self.cart_page.click_checkout()
        self.checkout_page.complete_checkout_information(
            test_checkout_info["first_name"],
            test_checkout_info["last_name"],
            test_checkout_info["postal_code"]
        )

        # Assert
        assert self.checkout_overview_page.is_on_checkout_overview_page(), "Failed to reach overview"

        subtotal = self.checkout_overview_page.get_subtotal_value()
        tax = self.checkout_overview_page.get_tax_value()
        total = self.checkout_overview_page.get_total_value()

        assert subtotal > 0, "Subtotal should be greater than 0"
        assert tax > 0, "Tax should be greater than 0"
        assert total > subtotal, "Total should be greater than subtotal"

        # Verify calculation: subtotal + tax = total
        assert self.checkout_overview_page.verify_price_calculation(), "Price calculation incorrect"

    def test_back_home_button_after_checkout(self, test_checkout_info):
        """Test Back Home button functionality after order completion."""
        # Arrange - Complete an order
        self.products_page.add_product_to_cart_by_index(0)
        self.products_page.click_shopping_cart()
        self.cart_page.click_checkout()
        self.checkout_page.complete_checkout_information(
            test_checkout_info["first_name"],
            test_checkout_info["last_name"],
            test_checkout_info["postal_code"]
        )
        self.checkout_overview_page.click_finish()
        assert self.checkout_complete_page.is_order_confirmed(), "Order not completed"

        # Act - Click Back Home
        self.checkout_complete_page.click_back_home()

        # Assert
        assert self.products_page.is_on_products_page(), "Failed to return to products page"
        assert self.products_page.get_cart_badge_count() == 0, "Cart should be empty after order completion"

    def test_checkout_cancel_at_information_step(self, test_checkout_info):
        """Test canceling checkout at information step."""
        # Arrange
        self.products_page.add_product_to_cart_by_index(0)
        self.products_page.click_shopping_cart()
        self.cart_page.click_checkout()
        assert self.checkout_page.is_on_checkout_page(), "Failed to reach checkout"

        # Act - Click cancel
        self.checkout_page.click_cancel()

        # Assert
        assert self.cart_page.is_on_cart_page(), "Should return to cart page after cancel"
        assert self.cart_page.get_cart_item_count() == 1, "Cart item should still be present"

    def test_checkout_cancel_at_overview_step(self, test_checkout_info):
        """Test canceling checkout at overview step."""
        # Arrange
        self.products_page.add_product_to_cart_by_index(0)
        self.products_page.click_shopping_cart()
        self.cart_page.click_checkout()
        self.checkout_page.complete_checkout_information(
            test_checkout_info["first_name"],
            test_checkout_info["last_name"],
            test_checkout_info["postal_code"]
        )
        assert self.checkout_overview_page.is_on_checkout_overview_page(), "Failed to reach overview"

        # Act - Click cancel
        self.checkout_overview_page.click_cancel()

        # Assert
        assert self.products_page.is_on_products_page(), "Should return to products page after cancel"
