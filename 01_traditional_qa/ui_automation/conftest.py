"""
Pytest configuration file with fixtures for UI automation tests.

This took a while to get right! The key was using webdriver-manager to handle
driver downloads automatically - no more manual driver management headaches.

Cross-browser support was easier than expected once I got the fixture structure right.
"""
import pytest
import logging
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager


# Configure logging - INFO level gives good detail without being too verbose
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)


def pytest_addoption(parser):
    """
    Add command-line options for pytest.

    These options make it easy to switch browsers and run headless for CI/CD.
    """
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests on: chrome, firefox, or edge"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )


@pytest.fixture(scope="function")
def browser(request):
    """Fixture to initialize and quit WebDriver."""
    browser_name = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    driver = None

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        # Disable automation detection - SauceDemo may block automated navigation
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

    elif browser_name == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        service = EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service, options=options)

    else:
        raise ValueError(f"Browser '{browser_name}' is not supported. Use chrome, firefox, or edge.")

    driver.maximize_window()
    driver.implicitly_wait(5)

    logging.info(f"Initialized {browser_name} browser")

    yield driver

    # Teardown: quit browser
    driver.quit()
    logging.info(f"Closed {browser_name} browser")


@pytest.fixture(scope="function")
def screenshot_on_failure(request, browser):
    """Fixture to capture screenshot on test failure."""
    yield
    if request.node.rep_call.failed:
        # Create screenshots directory if it doesn't exist
        screenshot_dir = os.path.join(os.path.dirname(__file__), "screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)

        # Generate screenshot filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_name = request.node.name
        screenshot_path = os.path.join(screenshot_dir, f"{test_name}_{timestamp}.png")

        # Capture screenshot
        browser.save_screenshot(screenshot_path)
        logging.info(f"Screenshot saved: {screenshot_path}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to make test result available in fixtures."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


@pytest.fixture
def test_credentials():
    """Fixture providing test credentials."""
    return {
        "valid": {
            "username": "standard_user",
            "password": "secret_sauce"
        },
        "locked_out": {
            "username": "locked_out_user",
            "password": "secret_sauce"
        },
        "problem_user": {
            "username": "problem_user",
            "password": "secret_sauce"
        },
        "performance_glitch": {
            "username": "performance_glitch_user",
            "password": "secret_sauce"
        },
        "invalid": {
            "username": "invalid_user",
            "password": "wrong_password"
        }
    }


@pytest.fixture
def test_checkout_info():
    """Fixture providing valid checkout information."""
    return {
        "first_name": "John",
        "last_name": "Doe",
        "postal_code": "12345"
    }


@pytest.fixture
def product_names():
    """Fixture providing list of available products."""
    return [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Fleece Jacket",
        "Sauce Labs Onesie",
        "Test.allTheThings() T-Shirt (Red)"
    ]
