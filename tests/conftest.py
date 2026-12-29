"""Shared pytest fixtures for the Employee Management System."""

import os
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

# Ensure application initialization uses SQLite during testing.
os.environ["DATABASE_URL"] = "sqlite+pysqlite:///:memory:"

from app.database.base import Base
from app.database.connection import get_db
from app.main import app


@pytest.fixture()
def client() -> Generator[TestClient]:
    """
    Create a test client with an isolated in-memory SQLite database.

    The test database is created before each test and cleaned up afterward.
    The application's original dependency overrides are restored after testing.

    Yields:
        TestClient: FastAPI test client connected to the test database.
    """
    testing_engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    testing_session_local = sessionmaker(
        bind=testing_engine,
        autoflush=False,
        autocommit=False,
    )

    previous_overrides = app.dependency_overrides.copy()

    def override_get_db() -> Generator[Session]:
        """Provide a database session connected to the test database."""
        database_session = testing_session_local()

        try:
            yield database_session
        finally:
            database_session.close()

    try:
        Base.metadata.create_all(bind=testing_engine)

        app.dependency_overrides[get_db] = override_get_db

        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.clear()
        app.dependency_overrides.update(previous_overrides)

        try:
            Base.metadata.drop_all(bind=testing_engine)
        finally:
            testing_engine.dispose()
