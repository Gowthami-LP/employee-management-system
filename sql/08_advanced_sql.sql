-- CASE
SELECT name, salary,
CASE WHEN salary >= 80000 THEN 'High'
     WHEN salary >= 40000 THEN 'Medium'
     ELSE 'Low' END AS salary_category
FROM employees;

-- NULL
SELECT * FROM employees WHERE department_id IS NULL;
SELECT * FROM employees WHERE department_id IS NOT NULL;

-- UNION (same number and compatible types of columns)
SELECT name FROM employees WHERE department_id = 1
UNION
SELECT name FROM employees WHERE department_id = 2;

-- VIEW
CREATE OR REPLACE VIEW employee_department_view AS
SELECT e.id, e.name, e.email, e.salary, d.name AS department_name
FROM employees e LEFT JOIN departments d ON d.id = e.department_id;

-- INDEX
CREATE INDEX IF NOT EXISTS idx_employees_name ON employees(name);

-- CTE
WITH high_earners AS (
    SELECT * FROM employees WHERE salary >= 60000
)
SELECT name, salary FROM high_earners ORDER BY salary DESC;

-- WINDOW FUNCTIONS
SELECT name, department_id, salary,
       ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) AS row_num,
       RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS salary_rank,
       DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS dense_salary_rank,
       LAG(salary) OVER (PARTITION BY department_id ORDER BY salary) AS previous_salary,
       LEAD(salary) OVER (PARTITION BY department_id ORDER BY salary) AS next_salary
FROM employees;

-- TRANSACTION example: run as one transaction in pgAdmin query tool
BEGIN;
UPDATE employees SET salary = salary - 1000 WHERE id = 1;
UPDATE employees SET salary = salary + 1000 WHERE id = 2;
COMMIT;
-- To undo before COMMIT, execute ROLLBACK instead.
