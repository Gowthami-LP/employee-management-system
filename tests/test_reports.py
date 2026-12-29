"""Tests for the Employee Management System reporting endpoints."""

from fastapi.testclient import TestClient


def test_health(client: TestClient) -> None:
    """Verify that the health endpoint reports the application as healthy."""

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_summary_empty_database(client: TestClient) -> None:
    """Verify that the summary reports zero employees in an empty database."""

    response = client.get("/reports/summary")

    assert response.status_code == 200

    summary_data = response.json()

    assert summary_data["total_employees"] == 0


def test_summary_counts_existing_employees(client: TestClient) -> None:
    """Verify that the summary counts employees stored in the database."""

    employee_payload = {
        "name": "Report Test Employee",
        "email": "report.employee@example.com",
        "age": 28,
        "salary": 45000,
        "joining_date": "2025-01-10",
        "is_active": True,
    }

    create_response = client.post("/employees", json=employee_payload)

    assert create_response.status_code == 201

    summary_response = client.get("/reports/summary")

    assert summary_response.status_code == 200
    assert summary_response.json()["total_employees"] == 1
