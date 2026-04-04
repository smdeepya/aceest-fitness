def test_add_workout(client):
    client.post("/clients", json={"name": "John"})

    res = client.post("/workouts", json={
        "client": "John",
        "date": "2025-01-01",
        "type": "Strength",
        "duration": 60,
        "notes": "Test workout"
    })

    assert res.status_code == 200

def test_get_workouts(client):
    client.post("/clients", json={"name": "John"})

    client.post("/workouts", json={
        "client": "John",
        "date": "2025-01-01",
        "type": "Strength",
        "duration": 60,
        "notes": "Test"
    })

    res = client.get("/workouts/John")
    assert res.status_code == 200
    assert len(res.get_json()) > 0