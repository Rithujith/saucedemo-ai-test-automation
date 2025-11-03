"""
Base Page Object Model class containing common methods used across all pages.

After dealing with flaky tests early on, I decided to centralize all wait logic here.
This approach has been a game-changer for test stability.
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
import logging


class BasePage:
    """
    Base class for all page objects with common functionality.

    Design decision: All waits and common actions go here to avoid code duplication
    across individual page objects. Learned this the hard way after initially
    duplicating wait logic everywhere.
    """

    def __init__(self, driver):
        """
        Initialize BasePage with WebDriver instance.

        Args:
            driver: Selenium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # 10s works well for SauceDemo's response times
        self.logger = logging.getLogger(__name__)

    def find_element(self, locator, timeout=10):
        """
        Find element with explicit wait.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
            timeout: Maximum wait time in seconds

        Returns:
            WebElement if found

        Raises:
            TimeoutException if element not found within timeout
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element
        except TimeoutException:
            self.logger.error(f"Element not found: {locator}")
            raise

    def find_elements(self, locator, timeout=10):
        """
        Find multiple elements with explicit wait.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
            timeout: Maximum wait time in seconds

        Returns:
            List of WebElements
        """
        try:
            elements = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(locator)
            )
            return elements
        except TimeoutException:
            self.logger.error(f"Elements not found: {locator}")
            return []

    def click(self, locator):
        """
        Click element with explicit wait for clickability.

        Note: Using element_to_be_clickable instead of just presence_of_element
        saved me from so many "element not clickable" errors. This waits for both
        visibility AND enabled state.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
        """
        try:
            element = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            self.logger.info(f"Clicked element: {locator}")
        except TimeoutException:
            self.logger.error(f"Element not clickable: {locator}")
            raise

    def send_keys(self, locator, text, clear_first=False):
        """
        Send keys to input field with explicit wait.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
            text: Text to send
            clear_first: Clear field before sending keys (default: False - SauceDemo form fields don't work with clear())
        """
        element = self.find_element(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)
        self.logger.info(f"Sent keys to element: {locator}")

    def get_text(self, locator):
        """
        Get text from element.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")

        Returns:
            String text content of element
        """
        element = self.find_element(locator)
        return element.text

    def is_element_visible(self, locator, timeout=5):
        """
        Check if element is visible.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
            timeout: Maximum wait time in seconds

        Returns:
            Boolean indicating visibility
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_element_present(self, locator):
        """
        Check if element is present in DOM.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")

        Returns:
            Boolean indicating presence
        """
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    def wait_for_url_contains(self, url_fragment, timeout=10):
        """
        Wait for URL to contain specific fragment.

        Args:
            url_fragment: String to check in URL
            timeout: Maximum wait time in seconds

        Returns:
            Boolean indicating if URL contains fragment
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.url_contains(url_fragment)
            )
            return True
        except TimeoutException:
            self.logger.error(f"URL does not contain: {url_fragment}")
            return False

    def get_current_url(self):
        """
        Get current page URL.

        Returns:
            Current URL as string
        """
        return self.driver.current_url

    def scroll_to_element(self, locator):
        """
        Scroll to element using JavaScript.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
        """
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def hover_over_element(self, locator):
        """
        Hover over element using ActionChains.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
        """
        element = self.find_element(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()

    def get_attribute(self, locator, attribute_name):
        """
        Get attribute value from element.

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
            attribute_name: Name of attribute to retrieve

        Returns:
            Attribute value as string
        """
        element = self.find_element(locator)
        return element.get_attribute(attribute_name)

    def take_screenshot(self, filename):
        """
        Take screenshot and save to file.

        Args:
            filename: Path/name for screenshot file
        """
        self.driver.save_screenshot(filename)
        self.logger.info(f"Screenshot saved: {filename}")

    def js_click(self, locator):
        """
        Click element using JavaScript (useful for elements that don't respond to regular clicks).

        Args:
            locator: Tuple of (By.LOCATOR_TYPE, "locator_value")
        """
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
        self.logger.info(f"JavaScript clicked element: {locator}")
