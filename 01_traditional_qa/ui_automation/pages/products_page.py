"""
Products Page Object Model for SauceDemo application.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class ProductsPage(BasePage):
    """Page Object Model for Products/Inventory Page."""

    # URL fragment
    URL_FRAGMENT = "/inventory.html"

    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    PRODUCT_ITEMS = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button[class*='btn_inventory']")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[class*='btn_inventory'][id*='remove']")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    SHOPPING_CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    HAMBURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        """
        Initialize ProductsPage.

        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def is_on_products_page(self):
        """
        Verify user is on products page.

        Returns:
            Boolean indicating if on products page
        """
        return self.wait_for_url_contains(self.URL_FRAGMENT)

    def get_page_title(self):
        """
        Get page title text.

        Returns:
            Page title string
        """
        return self.get_text(self.PAGE_TITLE)

    def get_product_count(self):
        """
        Get number of products displayed.

        Returns:
            Integer count of products
        """
        products = self.find_elements(self.PRODUCT_ITEMS)
        return len(products)

    def get_all_product_names(self):
        """
        Get list of all product names.

        Returns:
            List of product name strings
        """
        name_elements = self.find_elements(self.PRODUCT_NAMES)
        return [element.text for element in name_elements]

    def get_all_product_prices(self):
        """
        Get list of all product prices.

        Returns:
            List of price strings (e.g., "$29.99")
        """
        price_elements = self.find_elements(self.PRODUCT_PRICES)
        return [element.text for element in price_elements]

    def add_product_to_cart_by_name(self, product_name):
        """
        Add product to cart by product name.

        Args:
            product_name: Name of product to add
        """
        # Find the product by name and click its Add to Cart button
        # Using contains() to handle trailing spaces in class attribute
        add_button_locator = (By.XPATH, f"//div[contains(@class,'inventory_item_name') and normalize-space(text())='{product_name}']/ancestor::div[@class='inventory_item']//button")
        self.click(add_button_locator)
        self.logger.info(f"Added product to cart: {product_name}")

    def add_product_to_cart_by_index(self, index):
        """
        Add product to cart by index position.

        Args:
            index: Zero-based index of product (0-5)
        """
        buttons = self.find_elements(self.ADD_TO_CART_BUTTONS)
        if index < len(buttons):
            buttons[index].click()
            self.logger.info(f"Added product at index {index} to cart")

    def remove_product_from_cart_by_name(self, product_name):
        """
        Remove product from cart by product name.

        Args:
            product_name: Name of product to remove
        """
        # Using contains() to handle trailing spaces in class attribute
        remove_button_locator = (By.XPATH, f"//div[contains(@class,'inventory_item_name') and normalize-space(text())='{product_name}']/ancestor::div[@class='inventory_item']//button")
        self.click(remove_button_locator)
        self.logger.info(f"Removed product from cart: {product_name}")

    def select_sort_option(self, option_value):
        """
        Select sorting option from dropdown.

        Args:
            option_value: Value of option to select
                - "az" (Name A to Z)
                - "za" (Name Z to A)
                - "lohi" (Price low to high)
                - "hilo" (Price high to low)
        """
        dropdown_element = self.find_element(self.SORT_DROPDOWN)
        select = Select(dropdown_element)
        select.select_by_value(option_value)
        self.logger.info(f"Selected sort option: {option_value}")

    def get_cart_badge_count(self):
        """
        Get cart badge count (number of items in cart).

        Returns:
            Integer count or 0 if badge not visible
        """
        if self.is_element_visible(self.CART_BADGE, timeout=2):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def click_shopping_cart(self):
        """Click shopping cart icon to navigate to cart page."""
        # Using JS click because cart link has no href attribute
        self.js_click(self.SHOPPING_CART_LINK)
        self.logger.info("Clicked shopping cart icon")

    def open_hamburger_menu(self):
        """Open hamburger menu (sidebar)."""
        # Using JS click because SauceDemo uses JavaScript event handlers
        self.js_click(self.HAMBURGER_MENU)
        self.logger.info("Opened hamburger menu")

    def logout(self):
        """Logout from application."""
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        self.open_hamburger_menu()
        # Wait for logout link to be clickable after menu animation
        WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable(self.LOGOUT_LINK)
        )
        # Using JS click for logout link
        self.js_click(self.LOGOUT_LINK)
        self.logger.info("Clicked logout")

    def is_remove_button_displayed_for_product(self, product_name):
        """
        Check if Remove button is displayed for specific product.

        Args:
            product_name: Name of product to check

        Returns:
            Boolean indicating if Remove button is visible
        """
        # Using contains() to handle trailing spaces in class attribute
        remove_button_locator = (By.XPATH, f"//div[contains(@class,'inventory_item_name') and normalize-space(text())='{product_name}']/ancestor::div[@class='inventory_item']//button[contains(@id, 'remove')]")
        return self.is_element_visible(remove_button_locator, timeout=2)
