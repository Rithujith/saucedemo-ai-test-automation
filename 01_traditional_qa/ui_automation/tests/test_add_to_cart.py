"""
Test cases for adding items to cart.

Scenario 3: Add multiple items to cart
"""
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


class TestAddToCart:
    """Test suite for add to cart functionality."""

    @pytest.fixture(autouse=True)
    def setup(self, browser, test_credentials):
        """Setup - login before each test."""
        self.login_page = LoginPage(browser)
        self.products_page = ProductsPage(browser)
        self.cart_page = CartPage(browser)

        # Login with standard user
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        assert self.products_page.is_on_products_page(), "Login failed"

    def test_add_single_product_to_cart(self):
        """Test adding a single product to cart."""
        # Act
        self.products_page.add_product_to_cart_by_name("Sauce Labs Backpack")

        # Assert
        assert self.products_page.get_cart_badge_count() == 1, "Cart badge count incorrect"
        assert self.products_page.is_remove_button_displayed_for_product("Sauce Labs Backpack"), "Remove button not displayed"

    def test_add_multiple_products_to_cart(self):
        """Test adding multiple products to cart."""
        # Arrange
        products_to_add = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt"
        ]

        # Act
        for product in products_to_add:
            self.products_page.add_product_to_cart_by_name(product)

        # Assert
        assert self.products_page.get_cart_badge_count() == 3, "Cart badge count incorrect"

        # Verify all products show Remove button
        for product in products_to_add:
            assert self.products_page.is_remove_button_displayed_for_product(product), f"Remove button not displayed for {product}"

    def test_add_all_products_to_cart(self):
        """Test adding all 6 products to cart."""
        # Arrange
        all_products = self.products_page.get_all_product_names()

        # Act
        for product in all_products:
            self.products_page.add_product_to_cart_by_name(product)

        # Assert
        assert self.products_page.get_cart_badge_count() == 6, "Cart badge count should be 6"
        assert len(all_products) == 6, "Should have 6 products available"

    def test_cart_persistence_across_pages(self):
        """Test that cart items persist when navigating between pages."""
        # Arrange
        products_to_add = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]

        # Act
        for product in products_to_add:
            self.products_page.add_product_to_cart_by_name(product)

        initial_cart_count = self.products_page.get_cart_badge_count()

        # Navigate to cart and back
        self.products_page.click_shopping_cart()
        assert self.cart_page.is_on_cart_page(), "Failed to navigate to cart"

        self.cart_page.click_continue_shopping()
        assert self.products_page.is_on_products_page(), "Failed to return to products page"

        # Assert
        final_cart_count = self.products_page.get_cart_badge_count()
        assert final_cart_count == initial_cart_count, "Cart count changed after navigation"
        assert final_cart_count == 2, "Cart should still have 2 items"

    def test_verify_cart_contents(self):
        """Test that products added match cart contents."""
        # Arrange
        products_to_add = ["Sauce Labs Backpack", "Sauce Labs Onesie"]

        # Act
        for product in products_to_add:
            self.products_page.add_product_to_cart_by_name(product)

        self.products_page.click_shopping_cart()

        # Assert
        cart_items = self.cart_page.get_cart_item_names()
        assert len(cart_items) == 2, "Cart should have 2 items"
        for product in products_to_add:
            assert product in cart_items, f"{product} not found in cart"

    def test_add_product_by_index(self):
        """Test adding product to cart using index method."""
        # Act
        self.products_page.add_product_to_cart_by_index(0)  # First product

        # Assert
        assert self.products_page.get_cart_badge_count() == 1, "Cart badge count incorrect"

    @pytest.mark.parametrize("product_index", [0, 1, 2, 3, 4, 5])
    def test_add_each_product_individually(self, product_index):
        """Test adding each product to cart individually using parameterization."""
        # Act
        self.products_page.add_product_to_cart_by_index(product_index)

        # Assert
        assert self.products_page.get_cart_badge_count() == 1, f"Failed to add product at index {product_index}"
