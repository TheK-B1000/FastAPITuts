"""
Basic tests for Mission Control AI.

Run with:  pytest app/tests/ -v
"""

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_returns_200():
    """The root endpoint should return a 200 with app info."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "🟢 operational"
    assert "version" in data


def test_create_user():
    """Creating a user should return 201 and the user data."""
    response = client.post(
        "/users/",
        json={
            "username": "testpilot",
            "email": "pilot@missioncontrol.ai",
            "password": "launchcode123",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testpilot"
    assert data["email"] == "pilot@missioncontrol.ai"
    # Password should NOT appear in the response
    assert "password" not in data
    assert "hashed_password" not in data


def test_duplicate_email_rejected():
    """Registering with the same email twice should fail."""
    payload = {
        "username": "duplicate_user",
        "email": "dupe@missioncontrol.ai",
        "password": "test123",
    }
    client.post("/users/", json=payload)
    response = client.post(
        "/users/",
        json={**payload, "username": "different_name"},
    )
    assert response.status_code == 409


def test_get_nonexistent_user_returns_404():
    """Requesting a user that doesn't exist should 404."""
    response = client.get("/users/9999")
    assert response.status_code == 404


def test_create_and_get_post():
    """Create a post, then retrieve it by ID."""
    # Ensure user 1 exists (may already exist from earlier test)
    client.post(
        "/users/",
        json={
            "username": "author1",
            "email": "author@missioncontrol.ai",
            "password": "writepost",
        },
    )

    create_resp = client.post(
        "/posts/",
        json={
            "title": "First Mission Log",
            "content": "Systems nominal. Launch sequence initiated.",
        },
    )
    assert create_resp.status_code == 201
    post_id = create_resp.json()["id"]

    get_resp = client.get(f"/posts/{post_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == "First Mission Log"


def test_delete_post():
    """Deleting a post should return 204 No Content."""
    # Create a post first
    create_resp = client.post(
        "/posts/",
        json={"title": "To Delete", "content": "This will be removed."},
    )
    post_id = create_resp.json()["id"]

    delete_resp = client.delete(f"/posts/{post_id}")
    assert delete_resp.status_code == 204

    # Confirm it's gone
    get_resp = client.get(f"/posts/{post_id}")
    assert get_resp.status_code == 404


def test_auth_status():
    """Auth module should report phase 1."""
    response = client.get("/auth/status")
    assert response.status_code == 200
    assert response.json()["phase"] == 1
