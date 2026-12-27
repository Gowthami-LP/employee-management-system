-- =====================================================
-- 1. SELECT SPECIFIC COLUMNS FROM A VIEW
-- =====================================================

SELECT
    employee_name,
    email,
    department_name
FROM employee_details_view;


-- =====================================================
-- 2. FILTER VIEW DATA
-- Display employees whose salary is greater than 50000.
-- =====================================================

SELECT *
FROM employee_details_view
WHERE salary > 50000;


-- =====================================================
-- 3. SORT VIEW DATA
-- Display employees in descending order of salary.
-- =====================================================

SELECT *
FROM employee_details_view
ORDER BY salary DESC;


-- =====================================================
-- 4. FILTER DEPARTMENT SUMMARY
-- Display departments having more than one employee.
-- =====================================================

SELECT *
FROM department_summary_view
WHERE total_employees > 1;


-- =====================================================
-- 5. CHECK ALL AVAILABLE VIEWS
-- =====================================================

SELECT table_name
FROM information_schema.views
WHERE table_schema = 'public'
ORDER BY table_name;