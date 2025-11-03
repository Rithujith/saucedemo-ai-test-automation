"""
Checkout Overview Page Object Model for SauceDemo application.
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutOverviewPage(BasePage):
    """Page Object Model for Checkout Overview Page (Step 2)."""

    # URL fragment
    URL_FRAGMENT = "/checkout-step-two.html"

    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX_LABEL = (By.CLASS_NAME, "summary_tax_label")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")

    def __init__(self, driver):
        """
        Initialize CheckoutOverviewPage.

        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def is_on_checkout_overview_page(self):
        """
        Verify user is on checkout overview page.

        Returns:
            Boolean indicating if on checkout overview page
        """
        return self.wait_for_url_contains(self.URL_FRAGMENT)

    def get_page_title(self):
        """
        Get page title text.

        Returns:
            Page title string
        """
        return self.get_text(self.PAGE_TITLE)

    def get_cart_item_count(self):
        """
        Get number of items in order.

        Returns:
            Integer count of items
        """
        items = self.find_elements(self.CART_ITEMS)
        return len(items)

    def get_cart_item_names(self):
        """
        Get list of all item names in order.

        Returns:
            List of item name strings
        """
        name_elements = self.find_elements(self.CART_ITEM_NAMES)
        return [element.text for element in name_elements]

    def get_subtotal(self):
        """
        Get subtotal amount (before tax).

        Returns:
            Subtotal string (e.g., "Item total: $29.99")
        """
        return self.get_text(self.SUBTOTAL_LABEL)

    def get_subtotal_value(self):
        """
        Extract numeric subtotal value.

        Returns:
            Float value of subtotal
        """
        subtotal_text = self.get_subtotal()
        # Extract numeric value from "Item total: $29.99"
        return float(subtotal_text.split("$")[1])

    def get_tax(self):
        """
        Get tax amount.

        Returns:
            Tax string (e.g., "Tax: $2.40")
        """
        return self.get_text(self.TAX_LABEL)

    def get_tax_value(self):
        """
        Extract numeric tax value.

        Returns:
            Float value of tax
        """
        tax_text = self.get_tax()
        # Extract numeric value from "Tax: $2.40"
        return float(tax_text.split("$")[1])

    def get_total(self):
        """
        Get total amount (subtotal + tax).

        Returns:
            Total string (e.g., "Total: $32.39")
        """
        return self.get_text(self.TOTAL_LABEL)

    def get_total_value(self):
        """
        Extract numeric total value.

        Returns:
            Float value of total
        """
        total_text = self.get_total()
        # Extract numeric value from "Total: $32.39"
        return float(total_text.split("$")[1])

    def click_finish(self):
        """Click Finish button to complete order."""
        # Using JS click because SauceDemo uses JavaScript event handlers
        self.js_click(self.FINISH_BUTTON)
        self.logger.info("Clicked Finish button")

    def click_cancel(self):
        """Click Cancel button to return to products page."""
        # Using JS click because SauceDemo uses JavaScript event handlers
        self.js_click(self.CANCEL_BUTTON)
        self.logger.info("Clicked Cancel button")

    def verify_price_calculation(self):
        """
        Verify that subtotal + tax = total.

        Returns:
            Boolean indicating if calculation is correct
        """
        subtotal = self.get_subtotal_value()
        tax = self.get_tax_value()
        total = self.get_total_value()

        calculated_total = round(subtotal + tax, 2)
        is_correct = abs(calculated_total - total) < 0.01  # Allow for rounding

        self.logger.info(f"Price verification - Subtotal: ${subtotal}, Tax: ${tax}, Total: ${total}, Calculated: ${calculated_total}, Correct: {is_correct}")
        return is_correct
