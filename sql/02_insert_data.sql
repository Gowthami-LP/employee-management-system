INSERT INTO departments (name, location) VALUES
('IT', 'Bengaluru'), ('HR', 'Hyderabad'), ('Finance', 'Chennai'),
('Marketing', 'Bengaluru'), ('Operations', 'Pune');

INSERT INTO employees (name, email, age, salary, department_id, joining_date) VALUES
('Rahul Sharma', 'rahul@example.com', 28, 65000, 1, '2023-01-10'),
('Priya Reddy', 'priya@example.com', 26, 52000, 2, '2023-03-15'),
('Amit Kumar', 'amit@example.com', 31, 85000, 1, '2021-07-01'),
('Sneha Rao', 'sneha@example.com', 29, 45000, 3, '2022-11-20'),
('Arjun Das', 'arjun@example.com', 25, 38000, 4, '2024-02-05'),
('Meera Nair', 'meera@example.com', 32, 72000, 5, '2020-08-12'),
('Kiran Patel', 'kiran@example.com', 27, 41000, 1, '2023-09-18'),
('Divya Singh', 'divya@example.com', 30, 56000, 2, '2022-05-23'),
('Vikram Rao', 'vikram@example.com', 35, 91000, 3, '2019-04-11'),
('Ananya Bose', 'ananya@example.com', 24, 32000, 4, '2024-06-01');

INSERT INTO salaries (employee_id, basic_salary, bonus, effective_date)
SELECT id, salary, 5000, CURRENT_DATE FROM employees;

INSERT INTO attendance (employee_id, attendance_date, check_in, check_out, status)
SELECT id, CURRENT_DATE, CURRENT_TIMESTAMP - INTERVAL '8 hours',
       CURRENT_TIMESTAMP, 'Present'
FROM employees WHERE id <= 5;

INSERT INTO leave_requests (employee_id, start_date, end_date, reason, status) VALUES
(1, CURRENT_DATE + 7, CURRENT_DATE + 8, 'Personal work', 'Pending'),
(2, CURRENT_DATE + 10, CURRENT_DATE + 10, 'Medical appointment', 'Approved'),
(3, CURRENT_DATE + 14, CURRENT_DATE + 15, 'Family function', 'Pending'),
(4, CURRENT_DATE + 20, CURRENT_DATE + 21, 'Travel', 'Rejected'),
(5, CURRENT_DATE + 30, CURRENT_DATE + 30, 'Personal work', 'Pending');
