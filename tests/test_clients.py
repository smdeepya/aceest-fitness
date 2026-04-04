def test_add_client(client):
    res = client.post("/clients", json={"name": "John"})
    assert res.status_code == 200

def test_get_clients(client):
    client.post("/clients", json={"name": "John"})
    res = client.get("/clients")
    data = res.get_json()
    assert "John" in data