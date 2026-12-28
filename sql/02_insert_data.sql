
-- ============================================================
-- 02. INSERT SAMPLE DATA
-- Employee Management System
-- ============================================================

-- 1. INSERT DEPARTMENTS
-- ON CONFLICT prevents duplicate department names.

INSERT INTO departments (name, location)
VALUES
    ('IT', 'Bengaluru'),
    ('HR', 'Hyderabad'),
    ('Finance', 'Chennai'),
    ('Marketing', 'Bengaluru'),
    ('Operations', 'Pune')
ON CONFLICT (name) DO NOTHING;


-- 2. INSERT EMPLOYEES
-- is_active is explicitly set to TRUE.
-- Department IDs are retrieved using department names.

INSERT INTO employees
    (name, email, age, salary, department_id, joining_date, is_active)
SELECT
    sample.name,
    sample.email,
    sample.age,
    sample.salary,
    d.id,
    sample.joining_date,
    TRUE
FROM (
    VALUES
        ('Rahul Sharma', 'rahul@example.com', 28, 65000, 'IT', '2023-01-10'::DATE),
        ('Priya Reddy', 'priya@example.com', 26, 52000, 'HR', '2023-03-15'::DATE),
        ('Amit Kumar', 'amit@example.com', 31, 85000, 'IT', '2021-07-01'::DATE),
        ('Sneha Rao', 'sneha@example.com', 29, 45000, 'Finance', '2022-11-20'::DATE),
        ('Arjun Das', 'arjun@example.com', 25, 38000, 'Marketing', '2024-02-05'::DATE),
        ('Meera Nair', 'meera@example.com', 32, 72000, 'Operations', '2020-08-12'::DATE),
        ('Kiran Patel', 'kiran@example.com', 27, 41000, 'IT', '2023-09-18'::DATE),
        ('Divya Singh', 'divya@example.com', 30, 56000, 'HR', '2022-05-23'::DATE),
        ('Vikram Rao', 'vikram@example.com', 35, 91000, 'Finance', '2019-04-11'::DATE),
        ('Ananya Bose', 'ananya@example.com', 24, 32000, 'Marketing', '2024-06-01'::DATE)
) AS sample(name, email, age, salary, department_name, joining_date)
JOIN departments d
    ON d.name = sample.department_name
ON CONFLICT (email) DO NOTHING;


-- 3. INSERT SALARY RECORDS
-- Create salary records only when they do not already exist.

INSERT INTO salaries (employee_id, basic_salary, bonus, effective_date)
SELECT
    e.id,
    e.salary,
    5000,
    CURRENT_DATE
FROM employees e
WHERE NOT EXISTS (
    SELECT 1
    FROM salaries s
    WHERE s.employee_id = e.id
);


-- 4. INSERT ATTENDANCE RECORDS
-- Add attendance for the first five sample employees.

INSERT INTO attendance
    (employee_id, attendance_date, check_in, check_out, status)
SELECT
    e.id,
    CURRENT_DATE,
    CURRENT_TIMESTAMP - INTERVAL '8 hours',
    CURRENT_TIMESTAMP,
    'Present'
FROM employees e
WHERE e.email IN (
    'rahul@example.com',
    'priya@example.com',
    'amit@example.com',
    'sneha@example.com',
    'arjun@example.com'
)
AND NOT EXISTS (
    SELECT 1
    FROM attendance a
    WHERE a.employee_id = e.id
      AND a.attendance_date = CURRENT_DATE
);


-- 5. INSERT LEAVE REQUESTS
-- Employee IDs are retrieved using email addresses.

INSERT INTO leave_requests
    (employee_id, start_date, end_date, reason, status)
SELECT
    e.id,
    sample.start_date,
    sample.end_date,
    sample.reason,
    sample.status
FROM (
    VALUES
        ('rahul@example.com', CURRENT_DATE + 7, CURRENT_DATE + 8, 'Personal work', 'Pending'),
        ('priya@example.com', CURRENT_DATE + 10, CURRENT_DATE + 10, 'Medical appointment', 'Approved'),
        ('amit@example.com', CURRENT_DATE + 14, CURRENT_DATE + 15, 'Family function', 'Pending'),
        ('sneha@example.com', CURRENT_DATE + 20, CURRENT_DATE + 21, 'Travel', 'Rejected'),
        ('arjun@example.com', CURRENT_DATE + 30, CURRENT_DATE + 30, 'Personal work', 'Pending')
) AS sample(email, start_date, end_date, reason, status)
JOIN employees e
    ON e.email = sample.email
WHERE NOT EXISTS (
    SELECT 1
    FROM leave_requests lr
    WHERE lr.employee_id = e.id
      AND lr.start_date = sample.start_date
      AND lr.end_date = sample.end_date
      AND lr.reason = sample.reason
);

