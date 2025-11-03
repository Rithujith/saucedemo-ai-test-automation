"""
Pytest configuration file for API tests.
"""
import pytest
import logging
import json
import os
from utils.api_client import APIClient


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)


@pytest.fixture(scope="session")
def api_client():
    """Fixture to provide API client instance."""
    client = APIClient()
    yield client
    client.close()


@pytest.fixture(scope="function")
def api_client_function():
    """Fixture to provide fresh API client for each test function."""
    client = APIClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def test_data():
    """Fixture to load test data from JSON file."""
    test_data_path = os.path.join(os.path.dirname(__file__), "data", "test_data.json")
    with open(test_data_path, 'r') as file:
        data = json.load(file)
    return data


@pytest.fixture(scope="session")
def user_schema():
    """Fixture to load user JSON schema."""
    schema_path = os.path.join(os.path.dirname(__file__), "schemas", "user_schema.json")
    with open(schema_path, 'r') as file:
        schema = json.load(file)
    return schema


@pytest.fixture(scope="session")
def post_schema():
    """Fixture to load post JSON schema."""
    schema_path = os.path.join(os.path.dirname(__file__), "schemas", "post_schema.json")
    with open(schema_path, 'r') as file:
        schema = json.load(file)
    return schema


@pytest.fixture(scope="session")
def comment_schema():
    """Fixture to load comment JSON schema."""
    schema_path = os.path.join(os.path.dirname(__file__), "schemas", "comment_schema.json")
    with open(schema_path, 'r') as file:
        schema = json.load(file)
    return schema


@pytest.fixture
def created_post(api_client_function, test_data):
    """Fixture to create a post and clean up after test."""
    # Create post
    response = api_client_function.post("/posts", json=test_data["new_post"])
    post_data = response.json()
    post_id = post_data.get("id")

    yield post_data

    # Cleanup would happen here if API supported actual deletion
    # For JSONPlaceholder, deletion is simulated
    if post_id:
        api_client_function.delete(f"/posts/{post_id}")


@pytest.fixture
def created_user(api_client_function, test_data):
    """Fixture to create a user and clean up after test."""
    # Create user
    response = api_client_function.post("/users", json=test_data["new_user"])
    user_data = response.json()
    user_id = user_data.get("id")

    yield user_data

    # Cleanup would happen here if API supported actual deletion
    if user_id:
        api_client_function.delete(f"/users/{user_id}")
