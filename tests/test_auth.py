def test_login_success(client):
    res = client.post("/login", json={
        "username": "admin",
        "password": "admin"
    })
    assert res.status_code == 200
    assert "role" in res.get_json()

def test_login_fail(client):
    res = client.post("/login", json={
        "username": "wrong",
        "password": "wrong"
    })
    assert res.status_code == 401