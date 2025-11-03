"""
Test cases for product sorting and filtering functionality.

Scenario 2: Product search and filtering
"""
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


class TestProductSorting:
    """Test suite for product sorting and filtering."""

    @pytest.fixture(autouse=True)
    def setup(self, browser, test_credentials):
        """Setup - login before each test."""
        self.login_page = LoginPage(browser)
        self.products_page = ProductsPage(browser)

        # Login with standard user
        self.login_page.navigate_to_login_page()
        self.login_page.login(
            test_credentials["valid"]["username"],
            test_credentials["valid"]["password"]
        )
        assert self.products_page.is_on_products_page(), "Login failed"

    def test_default_product_sorting(self):
        """Test that products are sorted A-Z by default."""
        # Act
        product_names = self.products_page.get_all_product_names()

        # Assert
        expected_order = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Fleece Jacket",
            "Sauce Labs Onesie",
            "Test.allTheThings() T-Shirt (Red)"
        ]
        assert product_names == expected_order, f"Default sorting incorrect. Got: {product_names}"

    def test_sort_by_name_z_to_a(self):
        """Test sorting products by name (Z to A)."""
        # Act
        self.products_page.select_sort_option("za")
        product_names = self.products_page.get_all_product_names()

        # Assert
        expected_order = [
            "Test.allTheThings() T-Shirt (Red)",
            "Sauce Labs Onesie",
            "Sauce Labs Fleece Jacket",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Bike Light",
            "Sauce Labs Backpack"
        ]
        assert product_names == expected_order, f"Z-A sorting incorrect. Got: {product_names}"

    def test_sort_by_price_low_to_high(self):
        """Test sorting products by price (low to high)."""
        # Act
        self.products_page.select_sort_option("lohi")
        product_prices = self.products_page.get_all_product_prices()

        # Assert
        expected_order = ["$7.99", "$9.99", "$15.99", "$15.99", "$29.99", "$49.99"]
        assert product_prices == expected_order, f"Price low-to-high sorting incorrect. Got: {product_prices}"

        # Verify prices are in ascending order
        prices_float = [float(price.replace("$", "")) for price in product_prices]
        assert prices_float == sorted(prices_float), "Prices not in ascending order"

    def test_sort_by_price_high_to_low(self):
        """Test sorting products by price (high to low)."""
        # Act
        self.products_page.select_sort_option("hilo")
        product_prices = self.products_page.get_all_product_prices()

        # Assert
        expected_order = ["$49.99", "$29.99", "$15.99", "$15.99", "$9.99", "$7.99"]
        assert product_prices == expected_order, f"Price high-to-low sorting incorrect. Got: {product_prices}"

        # Verify prices are in descending order
        prices_float = [float(price.replace("$", "")) for price in product_prices]
        assert prices_float == sorted(prices_float, reverse=True), "Prices not in descending order"

    def test_product_count_after_sorting(self):
        """Test that product count remains the same after sorting."""
        # Arrange
        initial_count = self.products_page.get_product_count()

        # Act - test all sorting options
        sort_options = ["za", "lohi", "hilo", "az"]
        for option in sort_options:
            self.products_page.select_sort_option(option)
            current_count = self.products_page.get_product_count()

            # Assert
            assert current_count == initial_count, f"Product count changed after sorting with {option}"

    @pytest.mark.parametrize("sort_option", ["az", "za", "lohi", "hilo"])
    def test_all_sorting_options(self, sort_option):
        """Test all sorting options using parameterization."""
        # Act
        self.products_page.select_sort_option(sort_option)

        # Assert - verify page doesn't break and products are still displayed
        assert self.products_page.get_product_count() == 6, f"Sorting option {sort_option} broke product display"
        assert self.products_page.is_on_products_page(), "Navigation error after sorting"
