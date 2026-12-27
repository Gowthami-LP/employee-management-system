-- =====================================================
-- 1. EMPLOYEE DETAILS VIEW
-- Shows employee details along with department details.
-- =====================================================

CREATE OR REPLACE VIEW employee_details_view AS
SELECT
    e.id AS employee_id,
    e.name AS employee_name,
    e.email,
    e.age,
    e.salary,
    e.joining_date,
    e.is_active,
    d.name AS department_name,
    d.location AS department_location
FROM employees e
LEFT JOIN departments d
    ON e.department_id = d.id;


-- =====================================================
-- 2. DEPARTMENT SUMMARY VIEW
-- Shows employee count and salary summary by department.
-- =====================================================

CREATE OR REPLACE VIEW department_summary_view AS
SELECT
    d.id AS department_id,
    d.name AS department_name,
    COUNT(e.id) AS total_employees,
    COALESCE(AVG(e.salary), 0) AS average_salary,
    COALESCE(SUM(e.salary), 0) AS total_salary
FROM departments d
LEFT JOIN employees e
    ON d.id = e.department_id
GROUP BY d.id, d.name;


-- =====================================================
-- 3. EMPLOYEE SALARY VIEW
-- Shows employee details with salary information.
-- =====================================================

CREATE OR REPLACE VIEW employee_salary_view AS
SELECT
    e.id AS employee_id,
    e.name AS employee_name,
    e.email,
    s.basic_salary,
    s.bonus,
    (s.basic_salary + s.bonus) AS total_salary,
    s.effective_date
FROM employees e
INNER JOIN salaries s
    ON e.id = s.employee_id;


-- =====================================================
-- 4. DISPLAY THE VIEW DATA
-- =====================================================

SELECT * FROM employee_details_view;

SELECT * FROM department_summary_view;

SELECT * FROM employee_salary_view;