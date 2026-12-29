"""Main entry point for the Employee Management System API."""

import logging

from fastapi import FastAPI

from app.database.base import Base
from app.database.connection import engine
from app.logging_config import configure_logging
from app.routers import business, departments, employees

# Configure centralized application logging.
configure_logging()

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Employee Management System",
    version="1.0.0",
    description=("Learning project demonstrating SQL concepts through FastAPI and PostgreSQL."),
)


def initialize_database() -> None:
    """
    Initialize database tables required by the application.

    Creates missing tables using SQLAlchemy metadata.

    Raises:
        Exception: If database table initialization fails.
    """
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables initialized successfully.")

    except Exception:
        logger.exception("Failed to initialize database tables.")
        raise


# Initialize database tables during application startup.
initialize_database()

# Register application routers.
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
