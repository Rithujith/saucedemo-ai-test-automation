"""
Checkout Information Page Object Model for SauceDemo application.
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object Model for Checkout Information Page (Step 1)."""

    # URL fragment
    URL_FRAGMENT = "/checkout-step-one.html"

    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    ERROR_BUTTON = (By.CSS_SELECTOR, "button.error-button")

    def __init__(self, driver):
        """
        Initialize CheckoutPage.

        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def is_on_checkout_page(self):
        """
        Verify user is on checkout information page.

        Returns:
            Boolean indicating if on checkout page
        """
        return self.wait_for_url_contains(self.URL_FRAGMENT)

    def get_page_title(self):
        """
        Get page title text.

        Returns:
            Page title string
        """
        return self.get_text(self.PAGE_TITLE)

    def enter_first_name(self, first_name):
        """
        Enter first name in form.

        Args:
            first_name: First name string
        """
        # Click to focus, then send_keys to type (mimics manual user behavior)
        element = self.find_element(self.FIRST_NAME_INPUT)
        element.click()  # Focus the field first
        element.send_keys(first_name)  # Type the value
        self.logger.info(f"Entered first name: {first_name}")

    def enter_last_name(self, last_name):
        """
        Enter last name in form.

        Args:
            last_name: Last name string
        """
        # Click to focus, then send_keys to type (mimics manual user behavior)
        element = self.find_element(self.LAST_NAME_INPUT)
        element.click()  # Focus the field first
        element.send_keys(last_name)  # Type the value
        self.logger.info(f"Entered last name: {last_name}")

    def enter_postal_code(self, postal_code):
        """
        Enter postal code in form.

        Args:
            postal_code: Postal code string
        """
        # Click to focus, then send_keys to type (mimics manual user behavior)
        element = self.find_element(self.POSTAL_CODE_INPUT)
        element.click()  # Focus the field first
        element.send_keys(postal_code)  # Type the value
        self.logger.info(f"Entered postal code: {postal_code}")

    def click_continue(self):
        """Click Continue button to proceed to checkout overview."""
        from selenium.webdriver.common.keys import Keys
        import time

        # Postal field already has focus from entering postal code, just press ENTER
        postal_field = self.find_element(self.POSTAL_CODE_INPUT)
        time.sleep(0.3)  # Small wait to ensure field is ready
        postal_field.send_keys(Keys.ENTER)  # Press ENTER like manual user
        self.logger.info("Pressed ENTER to submit form")

    def click_cancel(self):
        """Click Cancel button to return to cart."""
        # Using JS click because SauceDemo uses JavaScript event handlers
        self.js_click(self.CANCEL_BUTTON)
        self.logger.info("Clicked Cancel button")

    def fill_checkout_form(self, first_name, last_name, postal_code):
        """
        Fill complete checkout information form.

        Args:
            first_name: First name string
            last_name: Last name string
            postal_code: Postal code string
        """
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
        self.logger.info("Filled checkout form")

    def complete_checkout_information(self, first_name, last_name, postal_code):
        """
        Fill form and click Continue.

        Args:
            first_name: First name string
            last_name: Last name string
            postal_code: Postal code string
        """
        self.fill_checkout_form(first_name, last_name, postal_code)
        self.click_continue()

    def get_error_message(self):
        """
        Get error message text if present.

        Returns:
            Error message text or empty string
        """
        if self.is_element_visible(self.ERROR_MESSAGE, timeout=3):
            return self.get_text(self.ERROR_MESSAGE)
        return ""

    def is_error_message_displayed(self):
        """
        Check if error message is displayed.

        Returns:
            Boolean indicating if error is displayed
        """
        return self.is_element_visible(self.ERROR_MESSAGE, timeout=3)
