from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from python import app


@pytest.fixture()
def profile_client():
    with TestClient(app) as client:
        yield client


def profile_payload(dob: date) -> dict[str, str]:
    return {
        "name": "Taylor Smith",
        "dob": dob.isoformat(),
        "email": "taylor@example.com",
        "phone": "+1234567890",
        "country": "Canada",
        "city": "Toronto",
        "gender": "Other",
    }


def test_create_profile(profile_client):
    response = profile_client.post("/profiles", json=profile_payload(date.today()))

    assert response.status_code == 200
    assert response.json()["message"] == "Profile created successfully"
    assert response.json()["profile"]["age"] == 0
    assert response.json()["profile"]["gender"] == "Other"


def test_create_profile_rejects_future_birth_date(profile_client):
    future_date = date.today() + timedelta(days=1)

    response = profile_client.post("/profiles", json=profile_payload(future_date))

    assert response.status_code == 422
    assert response.json()["detail"] == "Invalid date of birth"


def test_create_profile_rejects_invalid_email(profile_client):
    payload = profile_payload(date.today())
    payload["email"] = "not-an-email"

    response = profile_client.post("/profiles", json=payload)

    assert response.status_code == 422
