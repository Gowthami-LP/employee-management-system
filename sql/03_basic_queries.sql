-- SELECT
SELECT * FROM employees;
SELECT name, email, salary FROM employees;

-- UPDATE
UPDATE employees SET salary = 70000 WHERE id = 1;

-- DELETE (use a deliberately selected test row)
-- DELETE FROM employees WHERE id = 999;

-- ALTER: add a column
ALTER TABLE employees ADD COLUMN phone VARCHAR(20);

-- DDL practice: execute only when intentionally testing destructive commands.
-- TRUNCATE TABLE attendance RESTART IDENTITY;
-- DROP TABLE IF EXISTS temp_practice;
