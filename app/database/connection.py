"""Database configuration and session management."""

import logging
from collections.abc import Generator

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    """Load and validate database configuration from environment variables."""

    DATABASE_URL: str = Field(min_length=1)

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


# Load application settings.
settings = Settings()

# Create the SQLAlchemy database engine.
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
)

# Create a reusable database session factory.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


def get_db() -> Generator[Session]:
    """
    Provide a database session for an API request.

    Yields:
        Session: An active SQLAlchemy database session.

    Raises:
        SQLAlchemyError: If a database operation fails.
    """
    database_session: Session = SessionLocal()

    logger.debug("Database session created.")

    try:
        yield database_session

    except SQLAlchemyError:
        logger.exception("Database operation failed.")

        try:
            database_session.rollback()
            logger.info("Database transaction rolled back successfully.")

        except SQLAlchemyError:
            logger.exception("Database transaction rollback failed.")

        raise

    except Exception:
        # Roll back pending changes when another application error occurs.
        try:
            database_session.rollback()
            logger.debug("Database transaction rolled back after an application error.")

        except SQLAlchemyError:
            logger.exception("Database transaction rollback failed.")

        raise

    finally:
        try:
            database_session.close()
            logger.debug("Database session closed successfully.")

        except SQLAlchemyError:
            logger.exception("Failed to close database session.")
            raise
