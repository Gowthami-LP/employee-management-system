
-- ============================================================
-- 07. SQL SUBQUERIES
-- Employee Management System
-- ============================================================

-- A subquery is a query written inside another SQL query.
-- The inner query executes to provide data to the outer query.


-- ============================================================
-- 1. SCALAR SUBQUERY
-- Returns a single value.
-- Find employees earning more than the average salary.
-- ============================================================

SELECT *
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);


-- ============================================================
-- 2. SUBQUERY WITH IN
-- Returns multiple values.
-- Find employees who belong to departments in Bengaluru
-- or Hyderabad.
-- ============================================================

SELECT *
FROM employees
WHERE department_id IN (
    SELECT id
    FROM departments
    WHERE location IN ('Bengaluru', 'Hyderabad')
);


-- ============================================================
-- 3. SUBQUERY WITH NOT IN
-- Find employees who do not belong to the selected departments.
-- ============================================================

SELECT *
FROM employees
WHERE department_id NOT IN (
    SELECT id
    FROM departments
    WHERE location = 'Bengaluru'
);


-- ============================================================
-- 4. EXISTS SUBQUERY
-- Find departments that have at least one employee.
-- ============================================================

SELECT *
FROM departments d
WHERE EXISTS (
    SELECT 1
    FROM employees e
    WHERE e.department_id = d.id
);


-- ============================================================
-- 5. NOT EXISTS SUBQUERY
-- Find departments that do not have any employees.
-- ============================================================

SELECT *
FROM departments d
WHERE NOT EXISTS (
    SELECT 1
    FROM employees e
    WHERE e.department_id = d.id
);


-- ============================================================
-- 6. CORRELATED SUBQUERY
-- Find employees earning more than the average salary
-- of their own department.
-- ============================================================

SELECT e.*
FROM employees e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.department_id = e.department_id
);


-- ============================================================
-- 7. SUBQUERY WITH ANY
-- Find employees whose salary is greater than at least
-- one employee's salary in department 1.
-- ============================================================

SELECT *
FROM employees
WHERE salary > ANY (
    SELECT salary
    FROM employees
    WHERE department_id = 1
);


-- ============================================================
-- 8. SUBQUERY WITH ALL
-- Find employees whose salary is greater than every
-- employee's salary in department 1.
-- ============================================================

SELECT *
FROM employees
WHERE salary > ALL (
    SELECT salary
    FROM employees
    WHERE department_id = 1
);


-- ============================================================
-- 9. SUBQUERY IN FROM CLAUSE
-- Find departments whose average employee salary is
-- greater than 30000.
-- ============================================================

SELECT department_id, average_salary
FROM (
    SELECT department_id, AVG(salary) AS average_salary
    FROM employees
    WHERE department_id IS NOT NULL
    GROUP BY department_id
) AS department_salary
WHERE average_salary > 30000;


-- ============================================================
-- 10. SUBQUERY WITH MAX()
-- Find employees receiving the highest salary.
-- ============================================================

SELECT *
FROM employees
WHERE salary = (
    SELECT MAX(salary)
    FROM employees
);


-- ============================================================
-- 11. SUBQUERY WITH MIN()
-- Find employees receiving the lowest salary.
-- ============================================================

SELECT *
FROM employees
WHERE salary = (
    SELECT MIN(salary)
    FROM employees
);


-- ============================================================
-- 12. SUBQUERY WITH COUNT()
-- Find departments having more than 2 employees.
-- ============================================================

SELECT *
FROM departments d
WHERE (
    SELECT COUNT(*)
    FROM employees e
    WHERE e.department_id = d.id
) > 2;


-- ============================================================
-- 13. SUBQUERY WITH GROUP BY AND HAVING
-- Find employees working in departments where the
-- average salary is greater than 30000.
-- ============================================================

SELECT *
FROM employees
WHERE department_id IN (
    SELECT department_id
    FROM employees
    WHERE department_id IS NOT NULL
    GROUP BY department_id
    HAVING AVG(salary) > 30000
);


-- ============================================================
-- 14. SUBQUERY WITH MULTIPLE CONDITIONS
-- Find employees earning more than the average salary
-- and whose age is greater than 25.
-- ============================================================

SELECT *
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
)
AND age > 25;


-- ============================================================
-- 15. NESTED SUBQUERY
-- Find employees who work in the department that has
-- the highest average employee salary.
-- ============================================================

SELECT *
FROM employees
WHERE department_id = (
    SELECT department_id
    FROM employees
    WHERE department_id IS NOT NULL
    GROUP BY department_id
    ORDER BY AVG(salary) DESC
    LIMIT 1
);

