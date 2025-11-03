"""
Configuration file for API testing.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()


class Config:
    """API testing configuration."""

    # Base URL for JSONPlaceholder API
    BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")

    # Timeout settings (in seconds)
    REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))

    # Performance SLA (in milliseconds)
    MAX_RESPONSE_TIME = int(os.getenv("MAX_RESPONSE_TIME", "2000"))

    # Retry settings
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))

    # Headers
    DEFAULT_HEADERS = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    # Test data limits
    MAX_USERS = 10
    MAX_POSTS = 100
    MAX_COMMENTS = 500

    # Endpoints
    ENDPOINTS = {
        "users": "/users",
        "posts": "/posts",
        "comments": "/comments",
        "albums": "/albums",
        "photos": "/photos",
        "todos": "/todos"
    }
