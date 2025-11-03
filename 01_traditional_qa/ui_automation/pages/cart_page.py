"""
Cart Page Object Model for SauceDemo application.
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object Model for Shopping Cart Page."""

    # URL fragment
    URL_FRAGMENT = "/cart.html"

    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[class*='cart_button']")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        """
        Initialize CartPage.

        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def is_on_cart_page(self):
        """
        Verify user is on cart page.

        Returns:
            Boolean indicating if on cart page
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
        Get number of items in cart.

        Returns:
            Integer count of cart items
        """
        items = self.find_elements(self.CART_ITEMS)
        return len(items)

    def get_cart_item_names(self):
        """
        Get list of all item names in cart.

        Returns:
            List of item name strings
        """
        name_elements = self.find_elements(self.CART_ITEM_NAMES)
        return [element.text for element in name_elements]

    def get_cart_item_prices(self):
        """
        Get list of all item prices in cart.

        Returns:
            List of price strings
        """
        price_elements = self.find_elements(self.CART_ITEM_PRICES)
        return [element.text for element in price_elements]

    def remove_item_by_name(self, item_name):
        """
        Remove item from cart by name.

        Args:
            item_name: Name of item to remove
        """
        # Using contains() to handle trailing spaces in class attribute
        remove_button_locator = (By.XPATH, f"//div[contains(@class,'inventory_item_name') and normalize-space(text())='{item_name}']/ancestor::div[@class='cart_item']//button")
        self.click(remove_button_locator)
        self.logger.info(f"Removed item from cart: {item_name}")

    def remove_item_by_index(self, index):
        """
        Remove item from cart by index position.

        Args:
            index: Zero-based index of item
        """
        buttons = self.find_elements(self.REMOVE_BUTTONS)
        if index < len(buttons):
            buttons[index].click()
            self.logger.info(f"Removed item at index {index} from cart")

    def click_continue_shopping(self):
        """Click Continue Shopping button to return to products page."""
        # Using JS click because SauceDemo uses JavaScript event handlers
        self.js_click(self.CONTINUE_SHOPPING_BUTTON)
        self.logger.info("Clicked Continue Shopping")

    def click_checkout(self):
        """Click Checkout button to proceed to checkout."""
        # Using JS click because SauceDemo uses JavaScript event handlers
        self.js_click(self.CHECKOUT_BUTTON)
        self.logger.info("Clicked Checkout")

    def is_cart_empty(self):
        """
        Check if cart is empty.

        Returns:
            Boolean indicating if cart has no items
        """
        return self.get_cart_item_count() == 0

    def is_item_in_cart(self, item_name):
        """
        Check if specific item is in cart.

        Args:
            item_name: Name of item to check

        Returns:
            Boolean indicating if item is in cart
        """
        item_names = self.get_cart_item_names()
        return item_name in item_names
