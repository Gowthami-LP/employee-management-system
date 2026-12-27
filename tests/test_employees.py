def test_create_and_get_employee(client):
    department = client.post("/departments", json={"name": "Engineering", "location": "Bengaluru"})
    assert department.status_code == 201
    department_id = department.json()["id"]

    payload = {
        "name": "Test Employee",
        "email": "test.employee@example.com",
        "age": 25,
        "salary": 45000,
        "department_id": department_id,
        "joining_date": "2025-01-10",
        "is_active": True,
    }
    created = client.post("/employees", json=payload)
    assert created.status_code == 201
    employee_id = created.json()["id"]

    fetched = client.get(f"/employees/{employee_id}")
    assert fetched.status_code == 200
    assert fetched.json()["name"] == "Test Employee"

def test_duplicate_email_rejected(client):
    payload = {
        "name": "First Person", "email": "same@example.com", "age": 25,
        "salary": 30000, "joining_date": "2025-01-01", "is_active": True,
    }
    assert client.post("/employees", json=payload).status_code == 201
    payload["name"] = "Second Person"
    assert client.post("/employees", json=payload).status_code == 409

def test_employee_not_found(client):
    assert client.get("/employees/9999").status_code == 404
