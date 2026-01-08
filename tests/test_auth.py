def test_register_user(client):
    payload = {
        "email": "testuser@example.com",
        "password": "test1234"
    }

    response = client.post("/auth/register", json=payload)

    assert response.status_code == 201
    assert response.json()["email"] == payload["email"]
