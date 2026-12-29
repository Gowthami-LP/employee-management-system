"""Tests for Employee Management System employee endpoints."""

from fastapi.testclient import TestClient


def test_create_and_get_employee(client: TestClient) -> None:
    """Verify that an employee can be created and retrieved."""

    department_response = client.post(
        "/departments",
        json={
            "name": "Engineering",
            "location": "Bengaluru",
        },
    )

    assert department_response.status_code == 201

    department_id = department_response.json()["id"]

    employee_payload = {
        "name": "Test Employee",
        "email": "test.employee@example.com",
        "age": 25,
        "salary": 45000,
        "department_id": department_id,
        "joining_date": "2025-01-10",
        "is_active": True,
    }

    create_response = client.post("/employees", json=employee_payload)

    assert create_response.status_code == 201
    assert create_response.json()["name"] == "Test Employee"
    assert create_response.json()["email"] == "test.employee@example.com"

    employee_id = create_response.json()["id"]

    get_response = client.get(f"/employees/{employee_id}")

    assert get_response.status_code == 200
    assert get_response.json()["id"] == employee_id
    assert get_response.json()["name"] == "Test Employee"
    assert get_response.json()["email"] == "test.employee@example.com"


def test_duplicate_email_rejected(client: TestClient) -> None:
    """Verify that employees cannot share the same email address."""

    employee_payload = {
        "name": "First Person",
        "email": "same@example.com",
        "age": 25,
        "salary": 30000,
        "joining_date": "2025-01-01",
        "is_active": True,
    }

    first_response = client.post("/employees", json=employee_payload)

    assert first_response.status_code == 201

    duplicate_payload = {
        **employee_payload,
        "name": "Second Person",
    }

    duplicate_response = client.post("/employees", json=duplicate_payload)

    assert duplicate_response.status_code == 409
    assert "detail" in duplicate_response.json()


def test_employee_not_found(client: TestClient) -> None:
    """Verify that requesting a nonexistent employee returns HTTP 404."""

    response = client.get("/employees/9999")

    assert response.status_code == 404
    assert "detail" in response.json()


def test_employee_creation_rejects_invalid_email(client: TestClient) -> None:
    """Verify that employee creation rejects an invalid email address."""

    employee_payload = {
        "name": "Invalid Email Employee",
        "email": "invalid-email",
        "age": 25,
        "salary": 30000,
        "joining_date": "2025-01-01",
        "is_active": True,
    }

    response = client.post("/employees", json=employee_payload)

    assert response.status_code == 422


def test_employee_creation_rejects_missing_required_fields(
    client: TestClient,
) -> None:
    """Verify that employee creation rejects incomplete request data."""

    response = client.post(
        "/employees",
        json={
            "name": "Incomplete Employee",
        },
    )

    assert response.status_code == 422
