# Employee Management System

A beginner-friendly backend project for learning SQL concepts through PostgreSQL, FastAPI and SQLAlchemy.

## Features

- Employee and department CRUD
- Salary history
- Attendance records
- Leave requests and approval/rejection
- Filtering, sorting and pagination
- Department headcount and salary reports
- SQL scripts covering DDL, DML, filtering, joins, grouping, subqueries, views, indexes, CTEs, window functions and transactions
- SQLAlchemy ORM implementation of SQL subqueries

## Requirements

- Python 3.11+
- PostgreSQL 14+
- VS Code or another editor
- pgAdmin (optional)

## 1. Create the database

In PostgreSQL/pgAdmin, run:

```sql
CREATE DATABASE employee_management_db;
```

Connect to that database before running the SQL scripts.

## 2. Set up Python

Run these commands from the project folder (the folder containing `requirements.txt`).

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r .\requirements.txt
Copy-Item .\.env.example .\.env
```

Edit `.env` and replace `your_password` with your local PostgreSQL password.

URL-encode reserved characters in the password (for example, write `@` as `%40`).

## 3. Choose one schema creation method

**Recommended for learning SQL directly:** run `sql/01_create_tables.sql`, then `sql/02_insert_data.sql` in pgAdmin.

**Alternative for API-first setup:** do not run the SQL create/insert scripts; start the application and create records using the APIs. SQLAlchemy creates missing tables on startup.

Do not run both schema creation paths on a populated database without understanding the effects.

## 4. Start the API

The employee management API is the project's main application:

```powershell
uvicorn app.main:app --reload
```

Open Swagger UI:

- http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

The standalone profile API in `python.py` can be started separately:

```powershell
python -m pip install fastapi uvicorn "pydantic[email]"
uvicorn python:app --reload
```

Its Swagger UI is available at http://127.0.0.1:8000/docs.

## 5. Suggested learning order

1. Run `sql/01_create_tables.sql` and understand each constraint.
2. Run `sql/02_insert_data.sql`.
3. Practise SQL scripts 03 through 09 in order.
4. Practise SQL subqueries using PostgreSQL.
5. Practise SQL views using PostgreSQL.
6. Start FastAPI and test employee and department CRUD.
7. Test salary, attendance and leave endpoints.
8. Explore the reports endpoints.
9. Practise implementing SQL subqueries using Python and SQLAlchemy ORM.
10. Run the automated tests.

## 6. SQL Subqueries Practice

Practised different types of SQL subqueries using PostgreSQL and implemented subquery operations using SQLAlchemy ORM.

Topics covered:

- Scalar subqueries
- IN and NOT IN subqueries
- EXISTS and NOT EXISTS
- Correlated subqueries
- ANY and ALL operators
- Subqueries in the FROM clause
- Aggregate functions inside subqueries (MAX, MIN, COUNT and AVG)
- GROUP BY and HAVING with subqueries
- Nested subqueries
- UPDATE using subqueries
- DELETE using subqueries

## 7. SQL Views Practice

- Created views using CREATE VIEW and CREATE OR REPLACE VIEW.
- Retrieved data using SELECT queries from views.
- Used JOIN operations inside views.
- Created department summaries using COUNT, AVG, and SUM.
- Applied WHERE and ORDER BY conditions on views.
- Practiced renaming views using ALTER VIEW.
- Practiced removing views using DROP VIEW.

## 8. Run tests

```powershell
pytest -q
```

Tests use an isolated in-memory SQLite database so they do not modify your PostgreSQL learning database. PostgreSQL-specific SQL scripts should be tested against PostgreSQL.

## API endpoints

- `POST /employees`, `GET /employees`, `GET /employees/{id}`, `PUT /employees/{id}`, `DELETE /employees/{id}`
- `POST /departments`, `GET /departments`, `GET /departments/{id}`, `PUT /departments/{id}`, `DELETE /departments/{id}`
- `POST /salaries`, `GET /salaries/{employee_id}`
- `POST /attendance`, `GET /attendance`
- `POST /leaves`, `GET /leaves`, `PATCH /leaves/{id}/approve`, `PATCH /leaves/{id}/reject`
- `GET /reports/summary`
- `GET /reports/department-headcount`
- `GET /reports/salary-categories`
- `GET /reports/departments-without-employees`

## Important notes

- This is a learning starter project, not a production-hardened HR system.
- For production, add authentication/authorization, migrations with Alembic, audit logging, pagination limits, stronger validation and database backups.
- `Base.metadata.create_all()` is convenient for learning; use Alembic for schema changes in real deployments.
- The project uses hard delete for the DELETE employee endpoint to demonstrate SQL DELETE and foreign-key cascade behavior. Real HR systems commonly use deactivation/soft deletion instead.