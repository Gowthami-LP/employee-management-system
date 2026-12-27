-- Headcount by department, including departments with zero employees
SELECT d.name, COUNT(e.id) AS employee_count
FROM departments d
LEFT JOIN employees e ON e.department_id = d.id
GROUP BY d.id, d.name
ORDER BY d.name;

-- Total salary expense by department
SELECT d.name, COALESCE(SUM(e.salary), 0) AS salary_expense
FROM departments d
LEFT JOIN employees e ON e.department_id = d.id
GROUP BY d.id, d.name;

-- Highest-paid employee(s) per department
WITH ranked AS (
    SELECT e.*,
           RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS salary_rank
    FROM employees e
)
SELECT * FROM ranked WHERE salary_rank = 1;

-- Pending leave requests
SELECT e.name, l.start_date, l.end_date, l.reason
FROM leave_requests l
JOIN employees e ON e.id = l.employee_id
WHERE l.status = 'Pending';
