from fastapi import FastAPI
from app.database.base import Base
from app.database.connection import engine
from app import models  # Import models so SQLAlchemy registers their tables
from app.routers import employees, departments, business

app = FastAPI(
    title="Employee Management System",
    version="1.0.0",
    description="Learning project demonstrating SQL concepts through FastAPI and PostgreSQL.",
)

# For this learning project, create missing tables at startup.
# In production, use Alembic migrations instead.
Base.metadata.create_all(bind=engine)

app.include_router(employees.router)
app.include_router(departments.router)
app.include_router(business.router)

@app.get("/health", tags=["Health"])
def health():
    return {"status": "healthy"}
