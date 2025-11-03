"""
Test cases for POST requests to JSONPlaceholder API.
"""
import pytest
from config import Config


class TestPostRequests:
    """Test suite for POST requests."""

    def test_create_new_post(self, api_client, test_data, post_schema):
        """Test creating a new post."""
        # Arrange
        new_post = test_data["new_post"]

        # Act
        response = api_client.post("/posts", json=new_post)

        # Assert
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        created_post = response.json()

        assert "id" in created_post, "Response should include ID"
        assert created_post["userId"] == new_post["userId"]
        assert created_post["title"] == new_post["title"]
        assert created_post["body"] == new_post["body"]

    def test_create_new_user(self, api_client, test_data, user_schema):
        """Test creating a new user."""
        # Arrange
        new_user = test_data["new_user"]

        # Act
        response = api_client.post("/users", json=new_user)

        # Assert
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        created_user = response.json()

        assert "id" in created_user, "Response should include ID"
        assert created_user["name"] == new_user["name"]
        assert created_user["email"] == new_user["email"]
        assert created_user["username"] == new_user["username"]

    def test_create_new_comment(self, api_client, test_data):
        """Test creating a new comment."""
        # Arrange
        new_comment = test_data["new_comment"]

        # Act
        response = api_client.post("/comments", json=new_comment)

        # Assert
        assert response.status_code == 201
        created_comment = response.json()

        assert "id" in created_comment
        assert created_comment["postId"] == new_comment["postId"]
        assert created_comment["name"] == new_comment["name"]
        assert created_comment["email"] == new_comment["email"]
        assert created_comment["body"] == new_comment["body"]

    def test_create_post_with_missing_fields(self, api_client):
        """Test creating a post with missing required fields."""
        # Arrange
        incomplete_post = {
            "userId": 1
            # Missing title and body
        }

        # Act
        response = api_client.post("/posts", json=incomplete_post)

        # Assert
        # JSONPlaceholder accepts incomplete data, but in real API this should fail
        # This test documents the expected behavior
        assert response.status_code in [201, 400, 422], \
            "Should either accept (201) or reject (400/422) incomplete data"

    def test_create_post_with_empty_body(self, api_client):
        """Test creating a post with empty request body."""
        # Act
        response = api_client.post("/posts", json={})

        # Assert
        # JSONPlaceholder is lenient, but real APIs should return 400
        assert response.status_code in [201, 400], \
            "Should either accept (201) or reject (400) empty data"

    def test_create_post_response_time(self, api_client, test_data):
        """Test that POST request meets performance SLA."""
        # Arrange
        new_post = test_data["new_post"]

        # Act
        response = api_client.post("/posts", json=new_post)

        # Assert
        assert response.status_code == 201
        response_time = api_client.get_response_time()

        assert response_time < Config.MAX_RESPONSE_TIME, \
            f"Response time {response_time}ms exceeds SLA of {Config.MAX_RESPONSE_TIME}ms"

    @pytest.mark.parametrize("user_id", [1, 2, 3, 5, 10])
    def test_create_posts_for_different_users(self, api_client, user_id):
        """Test creating posts for different users."""
        # Arrange
        new_post = {
            "userId": user_id,
            "title": f"Test Post for User {user_id}",
            "body": f"This is a test post body for user {user_id}"
        }

        # Act
        response = api_client.post("/posts", json=new_post)

        # Assert
        assert response.status_code == 201
        created_post = response.json()
        assert created_post["userId"] == user_id

    def test_create_post_with_special_characters(self, api_client):
        """Test creating a post with special characters in content."""
        # Arrange
        new_post = {
            "userId": 1,
            "title": "Test with special chars: @#$%^&*()[]{}|\\",
            "body": "Body with unicode: émojis 😀 and symbols: © ® ™"
        }

        # Act
        response = api_client.post("/posts", json=new_post)

        # Assert
        assert response.status_code == 201
        created_post = response.json()
        assert created_post["title"] == new_post["title"]

    def test_create_post_with_very_long_content(self, api_client):
        """Test creating a post with very long content."""
        # Arrange
        new_post = {
            "userId": 1,
            "title": "A" * 1000,  # Very long title
            "body": "B" * 5000    # Very long body
        }

        # Act
        response = api_client.post("/posts", json=new_post)

        # Assert
        # Should either accept or reject gracefully
        assert response.status_code in [201, 400, 413], \
            "Should handle long content appropriately"

    def test_create_post_with_invalid_user_id(self, api_client):
        """Test creating a post with nonexistent user ID."""
        # Arrange
        new_post = {
            "userId": 99999,  # Nonexistent user
            "title": "Test Post",
            "body": "Test body"
        }

        # Act
        response = api_client.post("/posts", json=new_post)

        # Assert
        # JSONPlaceholder accepts this, but real API should validate foreign key
        assert response.status_code in [201, 400, 404], \
            "Should handle invalid user ID appropriately"
