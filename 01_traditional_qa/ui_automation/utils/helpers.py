"""
Utility helper functions for test automation.
"""
import json
import csv
import os
import logging


logger = logging.getLogger(__name__)


def load_json_data(filename):
    """
    Load test data from JSON file.

    Args:
        filename: Path to JSON file

    Returns:
        Dictionary with test data
    """
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
        logger.info(f"Loaded JSON data from: {filename}")
        return data
    except FileNotFoundError:
        logger.error(f"JSON file not found: {filename}")
        raise
    except json.JSONDecodeError:
        logger.error(f"Invalid JSON format in file: {filename}")
        raise


def load_csv_data(filename):
    """
    Load test data from CSV file.

    Args:
        filename: Path to CSV file

    Returns:
        List of dictionaries with test data
    """
    try:
        with open(filename, 'r') as file:
            reader = csv.DictReader(file)
            data = list(reader)
        logger.info(f"Loaded CSV data from: {filename}")
        return data
    except FileNotFoundError:
        logger.error(f"CSV file not found: {filename}")
        raise


def extract_price_value(price_string):
    """
    Extract numeric value from price string.

    Args:
        price_string: String like "$29.99"

    Returns:
        Float value
    """
    return float(price_string.replace("$", ""))


def calculate_total_price(prices):
    """
    Calculate total from list of price strings.

    Args:
        prices: List of price strings like ["$29.99", "$9.99"]

    Returns:
        Float total value
    """
    total = sum(extract_price_value(price) for price in prices)
    return round(total, 2)


def ensure_directory_exists(directory_path):
    """
    Create directory if it doesn't exist.

    Args:
        directory_path: Path to directory
    """
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)
        logger.info(f"Created directory: {directory_path}")
