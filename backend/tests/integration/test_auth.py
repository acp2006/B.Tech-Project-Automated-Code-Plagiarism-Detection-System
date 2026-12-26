import pytest

def test_auth_full_flow(client):
    # Admin login to authorize staff registration
    admin_login = client.post(
        "/api/v1/auth/login",
        data={"username": "admin@vit.ac.in", "password": "admin123"}
    )
    admin_token = admin_login.json()["access_token"]
    admin_headers = {"Authorization": f"Bearer {admin_token}"}

    # 1. Admin registers a faculty user
    reg_response = client.post(
        "/api/v1/auth/register",
        headers=admin_headers,
        json={
            "email": "faculty.flow@vit.ac.in",
            "password": "securepassword",
            "first_name": "Test",
            "last_name": "Faculty",
            "role": "FACULTY"
        }
    )
    assert reg_response.status_code == 201
    reg_data = reg_response.json()
    assert reg_data["email"] == "faculty.flow@vit.ac.in"
    assert reg_data["role"] == "FACULTY"
    assert "id" in reg_data

    # 2. Login with incorrect credentials (should fail)
    bad_login = client.post(
        "/api/v1/auth/login",
        data={"username": "faculty.flow@vit.ac.in", "password": "wrongpassword"}
    )
    assert bad_login.status_code == 401

    # 3. Login with correct credentials
    login_response = client.post(
        "/api/v1/auth/login",
        data={"username": "faculty.flow@vit.ac.in", "password": "securepassword"}
    )
    assert login_response.status_code == 200
    token_data = login_response.json()
    assert "access_token" in token_data
    assert "refresh_token" in token_data
    assert token_data["token_type"] == "bearer"
    access_token = token_data["access_token"]
    refresh_token = token_data["refresh_token"]

    # 4. Access protected /me route
    headers = {"Authorization": f"Bearer {access_token}"}
    me_response = client.get("/api/v1/auth/me", headers=headers)
    assert me_response.status_code == 200
    me_data = me_response.json()
    assert me_data["email"] == "faculty.flow@vit.ac.in"

    # 5. Refresh token
    refresh_resp = client.post("/api/v1/auth/refresh", json={"refresh_token": refresh_token})
    assert refresh_resp.status_code == 200
    new_token_data = refresh_resp.json()
    assert "access_token" in new_token_data

    # 6. Logout
    logout_resp = client.post("/api/v1/auth/logout", headers=headers)
    assert logout_resp.status_code == 200

    # 7. Access /me after logout (should fail)
    me_after_logout = client.get("/api/v1/auth/me", headers=headers)
    assert me_after_logout.status_code == 401
