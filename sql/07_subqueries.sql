-- Employees earning above the company average
SELECT * FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

-- Departments that have at least one employee
SELECT * FROM departments d
WHERE EXISTS (
    SELECT 1 FROM employees e WHERE e.department_id = d.id
);

-- Employees earning more than the average salary in their own department
SELECT e.*
FROM employees e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.department_id = e.department_id
);
