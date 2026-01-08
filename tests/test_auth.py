def test_register_user(client):
    payload = {
        "email": "testuser@example.com",
        "password": "test1234"
    }

    response = client.post("/user/register", json=payload)

    assert response.status_code == 200

    assert response.json()["email"] == payload["email"]
