SELECT COUNT(*) AS total_employees FROM employees;
SELECT SUM(salary) AS salary_expense FROM employees;
SELECT AVG(salary) AS average_salary FROM employees;
SELECT MIN(salary) AS minimum_salary, MAX(salary) AS maximum_salary FROM employees;

SELECT department_id, COUNT(*) AS employee_count
FROM employees
GROUP BY department_id;

SELECT department_id, AVG(salary) AS average_salary
FROM employees
GROUP BY department_id
HAVING AVG(salary) > 45000;
