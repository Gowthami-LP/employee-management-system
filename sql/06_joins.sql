-- INNER JOIN: only employees with a matching department
SELECT e.name, d.name AS department
FROM employees e
INNER JOIN departments d ON d.id = e.department_id;

-- LEFT JOIN: every employee, whether assigned to a department or not
SELECT e.name, d.name AS department
FROM employees e
LEFT JOIN departments d ON d.id = e.department_id;

-- RIGHT JOIN: every department, including empty departments
SELECT e.name, d.name AS department
FROM employees e
RIGHT JOIN departments d ON d.id = e.department_id;

-- CROSS JOIN: every employee-department combination
SELECT e.name, d.name AS department
FROM employees e CROSS JOIN departments d;
