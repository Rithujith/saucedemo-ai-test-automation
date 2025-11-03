"""
Checkout Complete Page Object Model for SauceDemo application.
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    """Page Object Model for Checkout Complete/Confirmation Page."""

    # URL fragment
    URL_FRAGMENT = "/checkout-complete.html"

    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    PONY_EXPRESS_IMAGE = (By.CLASS_NAME, "pony_express")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    def __init__(self, driver):
        """
        Initialize CheckoutCompletePage.

        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def is_on_checkout_complete_page(self):
        """
        Verify user is on checkout complete page.

        Returns:
            Boolean indicating if on checkout complete page
        """
        return self.wait_for_url_contains(self.URL_FRAGMENT)

    def get_page_title(self):
        """
        Get page title text.

        Returns:
            Page title string
        """
        return self.get_text(self.PAGE_TITLE)

    def get_complete_header(self):
        """
        Get confirmation header text.

        Returns:
            Header text (e.g., "Thank you for your order!")
        """
        return self.get_text(self.COMPLETE_HEADER)

    def get_complete_text(self):
        """
        Get confirmation message text.

        Returns:
            Confirmation message text
        """
        return self.get_text(self.COMPLETE_TEXT)

    def is_success_icon_displayed(self):
        """
        Check if success icon (pony express image) is displayed.

        Returns:
            Boolean indicating if icon is visible
        """
        return self.is_element_visible(self.PONY_EXPRESS_IMAGE)

    def click_back_home(self):
        """Click Back Home button to return to products page."""
        # Using JS click because SauceDemo uses JavaScript event handlers
        self.js_click(self.BACK_HOME_BUTTON)
        self.logger.info("Clicked Back Home button")

    def is_order_confirmed(self):
        """
        Verify order confirmation by checking header text.

        Returns:
            Boolean indicating if order is confirmed
        """
        header_text = self.get_complete_header()
        return "Thank you for your order" in header_text or "THANK YOU FOR YOUR ORDER" in header_text
