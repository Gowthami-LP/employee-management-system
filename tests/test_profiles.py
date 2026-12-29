"""Tests for the profile management API."""

from collections.abc import Generator
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from python import app


@pytest.fixture()
def profile_client() -> Generator[TestClient]:
    """
    Provide a test client for the profile API.

    Yields:
        TestClient: Client used to send requests to the profile API.
    """
    with TestClient(app) as test_client:
        yield test_client


def build_profile_payload(birth_date: date) -> dict[str, str]:
    """
    Build valid profile data for API testing.

    Args:
        birth_date: Date of birth to include in the profile.

    Returns:
        dict[str, str]: Profile request data.
    """
    return {
        "name": "Taylor Smith",
        "dob": birth_date.isoformat(),
        "email": "taylor@example.com",
        "phone": "+1234567890",
        "country": "Canada",
        "city": "Toronto",
        "gender": "Other",
    }


def test_create_profile(profile_client: TestClient) -> None:
    """Verify that a valid profile can be created successfully."""

    response = profile_client.post(
        "/profiles",
        json=build_profile_payload(date.today()),
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["message"] == "Profile created successfully"
    assert response_data["profile"]["name"] == "Taylor Smith"
    assert response_data["profile"]["email"] == "taylor@example.com"
    assert response_data["profile"]["age"] == 0
    assert response_data["profile"]["gender"] == "Other"


def test_create_profile_rejects_future_birth_date(
    profile_client: TestClient,
) -> None:
    """Verify that a future date of birth is rejected."""

    future_birth_date = date.today() + timedelta(days=1)

    response = profile_client.post(
        "/profiles",
        json=build_profile_payload(future_birth_date),
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Invalid date of birth"


def test_create_profile_rejects_invalid_email(
    profile_client: TestClient,
) -> None:
    """Verify that an invalid email address is rejected."""

    profile_data = build_profile_payload(date.today())
    profile_data["email"] = "not-an-email"

    response = profile_client.post(
        "/profiles",
        json=profile_data,
    )

    assert response.status_code == 422
