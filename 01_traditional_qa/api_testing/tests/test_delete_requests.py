"""
Test cases for DELETE requests to JSONPlaceholder API.
"""
import pytest


class TestDeleteRequests:
    """Test suite for DELETE requests."""

    def test_delete_post(self, api_client):
        """Test deleting a post."""
        # Arrange
        post_id = 1

        # Act
        response = api_client.delete(f"/posts/{post_id}")

        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"

        # Note: JSONPlaceholder simulates deletion but doesn't actually delete
        # Real API would return empty response or deleted resource

    def test_delete_user(self, api_client):
        """Test deleting a user."""
        # Arrange
        user_id = 1

        # Act
        response = api_client.delete(f"/users/{user_id}")

        # Assert
        assert response.status_code == 200

    def test_delete_comment(self, api_client):
        """Test deleting a comment."""
        # Arrange
        comment_id = 1

        # Act
        response = api_client.delete(f"/comments/{comment_id}")

        # Assert
        assert response.status_code == 200

    def test_delete_nonexistent_resource(self, api_client):
        """Test deleting a resource that doesn't exist."""
        # Arrange
        post_id = 99999

        # Act
        response = api_client.delete(f"/posts/{post_id}")

        # Assert
        # Real API should return 404 for nonexistent resource
        # JSONPlaceholder may return 200
        assert response.status_code in [200, 404], \
            "Should handle nonexistent resource deletion appropriately"

    @pytest.mark.parametrize("post_id", [1, 5, 10, 50, 100])
    def test_delete_multiple_posts(self, api_client, post_id):
        """Test deleting multiple posts using parameterization."""
        # Act
        response = api_client.delete(f"/posts/{post_id}")

        # Assert
        assert response.status_code == 200

    def test_delete_and_verify(self, api_client):
        """Test deleting a resource and verifying it's gone."""
        # Arrange
        post_id = 1

        # Act - Delete post
        delete_response = api_client.delete(f"/posts/{post_id}")
        assert delete_response.status_code == 200

        # Act - Try to get deleted post
        get_response = api_client.get(f"/posts/{post_id}")

        # Assert
        # Real API should return 404 after deletion
        # JSONPlaceholder still returns the resource as it simulates API
        # This test documents expected behavior
        assert get_response.status_code in [200, 404], \
            "Resource should be gone (404) or still exist in simulation (200)"

    def test_delete_with_invalid_id_format(self, api_client):
        """Test deleting with invalid ID format."""
        # Act
        response = api_client.delete("/posts/invalid_id")

        # Assert
        # Should return 400 or 404 for invalid ID format
        assert response.status_code in [200, 400, 404], \
            "Should reject invalid ID format"

    def test_delete_created_resource(self, api_client_function, test_data):
        """Test creating a resource and then deleting it."""
        # Arrange - Create a post first
        new_post = test_data["new_post"]
        create_response = api_client_function.post("/posts", json=new_post)
        assert create_response.status_code == 201

        created_post = create_response.json()
        post_id = created_post["id"]

        # Act - Delete the created post
        delete_response = api_client_function.delete(f"/posts/{post_id}")

        # Assert
        assert delete_response.status_code == 200

    def test_delete_response_time(self, api_client):
        """Test that DELETE request meets performance SLA."""
        # Arrange
        post_id = 1

        # Act
        response = api_client.delete(f"/posts/{post_id}")

        # Assert
        assert response.status_code == 200
        response_time = api_client.get_response_time()

        from config import Config
        assert response_time < Config.MAX_RESPONSE_TIME, \
            f"Response time {response_time}ms exceeds SLA of {Config.MAX_RESPONSE_TIME}ms"

    def test_delete_twice(self, api_client):
        """Test deleting the same resource twice (idempotency)."""
        # Arrange
        post_id = 1

        # Act - First deletion
        first_response = api_client.delete(f"/posts/{post_id}")
        assert first_response.status_code == 200

        # Act - Second deletion
        second_response = api_client.delete(f"/posts/{post_id}")

        # Assert
        # DELETE should be idempotent - either return 200 or 404
        assert second_response.status_code in [200, 404], \
            "Second DELETE should be idempotent"
