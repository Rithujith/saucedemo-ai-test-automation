"""
Test cases for removing items from cart.

Scenario 4: Remove items from cart
"""
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


class TestRemoveFromCart:
    """Test suite for remove from cart functionality."""

    @pytest.fixture(autouse=True)
    def setup(self, browser, test_credentials):
        """Setup - login and add products before each test."""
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

    def test_remove_product_from_products_page(self):
        """Test removing product from cart on products page."""
        # Arrange
        product = "Sauce Labs Backpack"
        self.products_page.add_product_to_cart_by_name(product)
        assert self.products_page.get_cart_badge_count() == 1, "Product not added"

        # Act
        self.products_page.remove_product_from_cart_by_name(product)

        # Assert
        assert self.products_page.get_cart_badge_count() == 0, "Cart badge should be 0"
        assert not self.products_page.is_remove_button_displayed_for_product(product), "Remove button still displayed"

    def test_remove_product_from_cart_page(self):
        """Test removing product from cart on cart page."""
        # Arrange
        product = "Sauce Labs Bike Light"
        self.products_page.add_product_to_cart_by_name(product)
        self.products_page.click_shopping_cart()
        assert self.cart_page.is_on_cart_page(), "Failed to navigate to cart"

        # Act
        self.cart_page.remove_item_by_name(product)

        # Assert
        assert self.cart_page.get_cart_item_count() == 0, "Cart should be empty"
        assert self.cart_page.is_cart_empty(), "Cart should be empty"

    def test_remove_multiple_products(self):
        """Test removing multiple products from cart."""
        # Arrange
        products = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Onesie"]
        for product in products:
            self.products_page.add_product_to_cart_by_name(product)
        assert self.products_page.get_cart_badge_count() == 3, "Not all products added"

        # Act - Remove all products
        for product in products:
            self.products_page.remove_product_from_cart_by_name(product)

        # Assert
        assert self.products_page.get_cart_badge_count() == 0, "Cart should be empty"

    def test_remove_one_product_from_multiple(self):
        """Test removing one product when multiple products are in cart."""
        # Arrange
        products = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
        for product in products:
            self.products_page.add_product_to_cart_by_name(product)
        assert self.products_page.get_cart_badge_count() == 2, "Products not added"

        self.products_page.click_shopping_cart()

        # Act - Remove only first product
        self.cart_page.remove_item_by_name(products[0])

        # Assert
        assert self.cart_page.get_cart_item_count() == 1, "Should have 1 item remaining"
        assert not self.cart_page.is_item_in_cart(products[0]), f"{products[0]} should be removed"
        assert self.cart_page.is_item_in_cart(products[1]), f"{products[1]} should remain"

    def test_remove_all_items_sequentially(self):
        """Test removing all items from cart one by one."""
        # Arrange
        products = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]
        for product in products:
            self.products_page.add_product_to_cart_by_name(product)

        self.products_page.click_shopping_cart()
        assert self.cart_page.get_cart_item_count() == 3, "Initial count incorrect"

        # Act & Assert - Remove items one by one
        for i, product in enumerate(products):
            self.cart_page.remove_item_by_name(product)
            expected_count = len(products) - (i + 1)
            assert self.cart_page.get_cart_item_count() == expected_count, f"Count should be {expected_count} after removing item {i+1}"

        # Final assertion - cart should be empty
        assert self.cart_page.is_cart_empty(), "Cart should be empty after removing all items"

    def test_cart_badge_updates_after_removal(self):
        """Test that cart badge updates correctly after item removal."""
        # Arrange
        self.products_page.add_product_to_cart_by_index(0)
        self.products_page.add_product_to_cart_by_index(1)
        initial_count = self.products_page.get_cart_badge_count()
        assert initial_count == 2, "Initial cart count should be 2"

        # Act - Remove one item from products page
        products = self.products_page.get_all_product_names()
        self.products_page.remove_product_from_cart_by_name(products[0])

        # Assert
        updated_count = self.products_page.get_cart_badge_count()
        assert updated_count == 1, "Cart badge should show 1 after removal"

    def test_remove_and_re_add_product(self):
        """Test removing a product and adding it back."""
        # Arrange
        product = "Sauce Labs Fleece Jacket"

        # Act - Add product
        self.products_page.add_product_to_cart_by_name(product)
        assert self.products_page.get_cart_badge_count() == 1, "Product not added"

        # Act - Remove product
        self.products_page.remove_product_from_cart_by_name(product)
        assert self.products_page.get_cart_badge_count() == 0, "Product not removed"

        # Act - Re-add product
        self.products_page.add_product_to_cart_by_name(product)

        # Assert
        assert self.products_page.get_cart_badge_count() == 1, "Product not re-added"
        assert self.products_page.is_remove_button_displayed_for_product(product), "Remove button not displayed after re-add"
