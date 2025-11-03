"""
Test cases for PUT and PATCH requests to JSONPlaceholder API.
"""
import pytest


class TestPutPatchRequests:
    """Test suite for PUT and PATCH requests."""

    def test_update_post_with_put(self, api_client, test_data):
        """Test updating a post using PUT (replace entire resource)."""
        # Arrange
        post_id = 1
        updated_post = {
            "userId": 1,
            "id": post_id,
            "title": "Updated Post Title",
            "body": "This is the updated post body content."
        }

        # Act
        response = api_client.put(f"/posts/{post_id}", json=updated_post)

        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        result = response.json()

        assert result["id"] == post_id
        assert result["title"] == updated_post["title"]
        assert result["body"] == updated_post["body"]
        assert result["userId"] == updated_post["userId"]

    def test_update_user_with_put(self, api_client):
        """Test updating a user using PUT."""
        # Arrange
        user_id = 1
        updated_user = {
            "id": user_id,
            "name": "Updated User Name",
            "username": "updateduser",
            "email": "updated@example.com"
        }

        # Act
        response = api_client.put(f"/users/{user_id}", json=updated_user)

        # Assert
        assert response.status_code == 200
        result = response.json()

        assert result["id"] == user_id
        assert result["name"] == updated_user["name"]
        assert result["email"] == updated_user["email"]

    def test_partial_update_post_with_patch(self, api_client):
        """Test partially updating a post using PATCH."""
        # Arrange
        post_id = 1
        partial_update = {
            "title": "Partially Updated Title"
        }

        # Act
        response = api_client.patch(f"/posts/{post_id}", json=partial_update)

        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        result = response.json()

        assert result["id"] == post_id
        assert result["title"] == partial_update["title"]
        # Other fields should remain (though JSONPlaceholder may not actually persist)
        assert "body" in result
        assert "userId" in result

    def test_partial_update_user_with_patch(self, api_client):
        """Test partially updating a user using PATCH."""
        # Arrange
        user_id = 1
        partial_update = {
            "email": "newemail@example.com"
        }

        # Act
        response = api_client.patch(f"/users/{user_id}", json=partial_update)

        # Assert
        assert response.status_code == 200
        result = response.json()

        assert result["id"] == user_id
        assert result["email"] == partial_update["email"]

    def test_update_nonexistent_post(self, api_client):
        """Test updating a post that doesn't exist."""
        # Arrange
        post_id = 99999
        updated_post = {
            "userId": 1,
            "id": post_id,
            "title": "Update Nonexistent Post",
            "body": "This should fail"
        }

        # Act
        response = api_client.put(f"/posts/{post_id}", json=updated_post)

        # Assert
        # JSONPlaceholder returns 200 even for nonexistent resources
        # Real API should return 404
        assert response.status_code in [200, 404, 500], \
            "Should return 404 for nonexistent resource or 200 if creating"

    def test_update_post_with_empty_fields(self, api_client):
        """Test updating a post with empty field values."""
        # Arrange
        post_id = 1
        updated_post = {
            "userId": 1,
            "id": post_id,
            "title": "",  # Empty title
            "body": ""    # Empty body
        }

        # Act
        response = api_client.put(f"/posts/{post_id}", json=updated_post)

        # Assert
        # Should either accept or reject empty fields
        assert response.status_code in [200, 400, 422], \
            "Should handle empty fields appropriately"

    def test_patch_with_invalid_field(self, api_client):
        """Test PATCH with field that doesn't exist in schema."""
        # Arrange
        post_id = 1
        invalid_update = {
            "nonexistent_field": "some value"
        }

        # Act
        response = api_client.patch(f"/posts/{post_id}", json=invalid_update)

        # Assert
        # JSONPlaceholder is lenient, but real APIs should handle this
        assert response.status_code in [200, 400], \
            "Should handle invalid fields appropriately"

    @pytest.mark.parametrize("post_id", [1, 5, 10, 50, 100])
    def test_update_multiple_posts(self, api_client, post_id):
        """Test updating multiple posts using parameterization."""
        # Arrange
        updated_post = {
            "title": f"Updated Post {post_id}",
            "body": f"Updated content for post {post_id}"
        }

        # Act
        response = api_client.patch(f"/posts/{post_id}", json=updated_post)

        # Assert
        assert response.status_code == 200
        result = response.json()
        assert result["title"] == updated_post["title"]

    def test_update_with_different_data_types(self, api_client):
        """Test updating with different data types (type validation)."""
        # Arrange
        post_id = 1
        invalid_update = {
            "userId": "not_a_number",  # Should be integer
            "title": 12345,            # Should be string
            "body": {"nested": "object"}  # Should be string
        }

        # Act
        response = api_client.patch(f"/posts/{post_id}", json=invalid_update)

        # Assert
        # Real API should validate data types
        assert response.status_code in [200, 400, 422], \
            "Should handle type mismatches appropriately"

    def test_put_vs_patch_behavior(self, api_client):
        """Test the difference between PUT (replace) and PATCH (update)."""
        # Arrange
        post_id = 1

        # Get original post
        original_response = api_client.get(f"/posts/{post_id}")
        original_post = original_response.json()

        # Partial update with PATCH
        patch_data = {"title": "PATCH Updated Title"}
        patch_response = api_client.patch(f"/posts/{post_id}", json=patch_data)

        # Assert - PATCH should update only specified fields
        assert patch_response.status_code == 200
        patched_post = patch_response.json()
        assert patched_post["title"] == "PATCH Updated Title"
        assert "body" in patched_post  # Other fields should remain

        # Full replacement with PUT
        put_data = {
            "userId": 1,
            "id": post_id,
            "title": "PUT Replaced Title",
            "body": "PUT Replaced Body"
        }
        put_response = api_client.put(f"/posts/{post_id}", json=put_data)

        # Assert - PUT should replace entire resource
        assert put_response.status_code == 200
        put_post = put_response.json()
        assert put_post["title"] == "PUT Replaced Title"
        assert put_post["body"] == "PUT Replaced Body"
