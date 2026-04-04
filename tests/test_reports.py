def test_generate_program(client):
    client.post("/clients", json={"name": "John"})

    res = client.get("/program/John")
    assert res.status_code == 200
    assert "program" in res.get_json()

def test_generate_pdf(client):
    client.post("/clients", json={"name": "John"})

    res = client.get("/report/John")
    assert res.status_code == 200
    assert "file" in res.get_json()