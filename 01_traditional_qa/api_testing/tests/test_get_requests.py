"""
Test cases for GET requests to JSONPlaceholder API.
"""
import pytest
from jsonschema import validate, ValidationError
from config import Config


class TestGetRequests:
    """Test suite for GET requests."""

    def test_get_all_users(self, api_client, user_schema):
        """Test retrieving all users."""
        # Act
        response = api_client.get("/users")

        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert response.headers["Content-Type"] == "application/json; charset=utf-8"

        users = response.json()
        assert isinstance(users, list), "Response should be a list"
        assert len(users) == 10, "Should return 10 users"

        # Validate schema for first user
        validate(instance=users[0], schema=user_schema)

    def test_get_single_user_by_id(self, api_client, user_schema):
        """Test retrieving a single user by ID."""
        # Act
        user_id = 1
        response = api_client.get(f"/users/{user_id}")

        # Assert
        assert response.status_code == 200
        user = response.json()

        assert user["id"] == user_id
        assert "name" in user
        assert "email" in user
        assert "username" in user

        # Validate against schema
        validate(instance=user, schema=user_schema)

    @pytest.mark.parametrize("user_id", [1, 2, 3, 5, 10])
    def test_get_multiple_users_by_id(self, api_client, user_id):
        """Test retrieving multiple users by different IDs."""
        # Act
        response = api_client.get(f"/users/{user_id}")

        # Assert
        assert response.status_code == 200
        user = response.json()
        assert user["id"] == user_id

    def test_get_all_posts(self, api_client, post_schema):
        """Test retrieving all posts."""
        # Act
        response = api_client.get("/posts")

        # Assert
        assert response.status_code == 200
        posts = response.json()

        assert isinstance(posts, list)
        assert len(posts) == 100, "Should return 100 posts"

        # Validate schema for first post
        validate(instance=posts[0], schema=post_schema)

    def test_get_single_post_by_id(self, api_client, post_schema):
        """Test retrieving a single post by ID."""
        # Act
        post_id = 1
        response = api_client.get(f"/posts/{post_id}")

        # Assert
        assert response.status_code == 200
        post = response.json()

        assert post["id"] == post_id
        assert "userId" in post
        assert "title" in post
        assert "body" in post

        # Validate against schema
        validate(instance=post, schema=post_schema)

    def test_get_posts_by_user_id(self, api_client):
        """Test retrieving posts filtered by user ID."""
        # Act
        user_id = 1
        response = api_client.get("/posts", params={"userId": user_id})

        # Assert
        assert response.status_code == 200
        posts = response.json()

        assert isinstance(posts, list)
        assert len(posts) > 0, "Should return at least one post"

        # Verify all posts belong to the specified user
        for post in posts:
            assert post["userId"] == user_id

    def test_get_comments_for_post(self, api_client, comment_schema):
        """Test retrieving comments for a specific post."""
        # Act
        post_id = 1
        response = api_client.get(f"/posts/{post_id}/comments")

        # Assert
        assert response.status_code == 200
        comments = response.json()

        assert isinstance(comments, list)
        assert len(comments) > 0, "Should return comments for post"

        # Verify all comments belong to the specified post
        for comment in comments:
            assert comment["postId"] == post_id

        # Validate schema for first comment
        validate(instance=comments[0], schema=comment_schema)

    def test_get_user_albums(self, api_client):
        """Test retrieving albums for a specific user."""
        # Act
        user_id = 1
        response = api_client.get(f"/users/{user_id}/albums")

        # Assert
        assert response.status_code == 200
        albums = response.json()

        assert isinstance(albums, list)
        assert len(albums) > 0, "User should have at least one album"

        # Verify all albums belong to the specified user
        for album in albums:
            assert album["userId"] == user_id

    def test_get_response_time_performance(self, api_client):
        """Test that GET requests meet performance SLA."""
        # Act
        response = api_client.get("/users")

        # Assert
        assert response.status_code == 200
        response_time = api_client.get_response_time()

        assert response_time < Config.MAX_RESPONSE_TIME, \
            f"Response time {response_time}ms exceeds SLA of {Config.MAX_RESPONSE_TIME}ms"

    def test_get_nonexistent_resource(self, api_client):
        """Test retrieving a resource that doesn't exist."""
        # Act
        response = api_client.get("/users/99999")

        # Assert
        assert response.status_code == 404, "Should return 404 for nonexistent resource"

    def test_get_response_headers(self, api_client):
        """Test that response headers are correct."""
        # Act
        response = api_client.get("/users")

        # Assert
        assert response.status_code == 200
        assert "Content-Type" in response.headers
        assert "application/json" in response.headers["Content-Type"]
        assert "Content-Length" in response.headers
