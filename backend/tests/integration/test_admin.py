import pytest

def test_admin_user_management(client):
    # Log in as seeded Admin
    seed_admin_login = client.post(
        "/api/v1/auth/login",
        data={"username": "admin@vit.ac.in", "password": "admin123"}
    )
    assert seed_admin_login.status_code == 200
    seed_admin_token = seed_admin_login.json()["access_token"]
    seed_admin_headers = {"Authorization": f"Bearer {seed_admin_token}"}

    # 1. Register a new Admin using Seeded Admin Token
    admin_reg = client.post(
        "/api/v1/auth/register",
        headers=seed_admin_headers,
        json={
            "email": "test_admin_mgmt@vit.ac.in",
            "password": "adminpassword",
            "first_name": "System",
            "last_name": "Admin",
            "role": "ADMIN"
        }
    )
    assert admin_reg.status_code == 201
    
    # 2. Register an HOD using Seeded Admin Token
    hod_reg = client.post(
        "/api/v1/auth/register",
        headers=seed_admin_headers,
        json={
            "email": "temp_hod@vit.ac.in",
            "password": "hodpassword",
            "first_name": "Temp",
            "last_name": "HOD",
            "role": "HOD"
        }
    )
    assert hod_reg.status_code == 201
    hod_id = hod_reg.json()["id"]

    # 3. Logins
    admin_login = client.post(
        "/api/v1/auth/login",
        data={"username": "test_admin_mgmt@vit.ac.in", "password": "adminpassword"}
    )
    admin_token = admin_login.json()["access_token"]
    admin_headers = {"Authorization": f"Bearer {admin_token}"}

    hod_login = client.post(
        "/api/v1/auth/login",
        data={"username": "temp_hod@vit.ac.in", "password": "hodpassword"}
    )
    hod_token = hod_login.json()["access_token"]
    hod_headers = {"Authorization": f"Bearer {hod_token}"}

    # 4. HOD tries to list all users (should return 403 Forbidden)
    hod_list = client.get("/api/v1/auth/users", headers=hod_headers)
    assert hod_list.status_code == 403

    # 5. Admin lists all users (should succeed)
    admin_list = client.get("/api/v1/auth/users", headers=admin_headers)
    assert admin_list.status_code == 200
    users_list = admin_list.json()
    assert len(users_list) >= 2

    # 6. Admin updates HOD account details
    update_response = client.put(
        f"/api/v1/auth/users/{hod_id}",
        headers=admin_headers,
        json={
            "email": "updated_hod@vit.ac.in",
            "first_name": "UpdatedName",
            "last_name": "UpdatedSurname",
            "role": "HOD"
        }
    )
    assert update_response.status_code == 200
    update_data = update_response.json()
    assert update_data["first_name"] == "UpdatedName"
    assert update_data["email"] == "updated_hod@vit.ac.in"

    # 7. Admin deletes HOD account
    delete_response = client.delete(f"/api/v1/auth/users/{hod_id}", headers=admin_headers)
    assert delete_response.status_code == 200

    # 8. Check deletion
    admin_list_after = client.get("/api/v1/auth/users", headers=admin_headers)
    assert all(u["id"] != hod_id for u in admin_list_after.json())
