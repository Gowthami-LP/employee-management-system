
"""Main entry point for the Employee Management System API."""

import logging

from fastapi import FastAPI

from app import models
from app.database.base import Base
from app.database.connection import engine
from app.logging_config import configure_logging
from app.routers import business, departments, employees


# Configure logging before handling application requests.
configure_logging()

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Employee Management System",
    version="1.0.0",
    description=(
        "Learning project demonstrating SQL concepts "
        "through FastAPI and PostgreSQL."
    ),
)


# Create missing database tables for this learning project.
# Use Alembic migrations for production applications.
Base.metadata.create_all(bind=engine)

app.include_router(employees.router)
app.include_router(departments.router)
app.include_router(business.router)


@app.get("/health", tags=["Health"])
def check_application_health() -> dict[str, str]:
    """
    Check whether the Employee Management System API is running.

    Returns:
        dict[str, str]: Application health status.
    """
    logger.info("Health endpoint accessed.")

    return {"status": "healthy"}
