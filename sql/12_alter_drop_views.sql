-- =====================================================
-- 1. RENAME A VIEW
-- =====================================================

ALTER VIEW employee_details_view
RENAME TO employee_information_view;


-- =====================================================
-- 2. CHECK THE RENAMED VIEW
-- =====================================================

SELECT *
FROM employee_information_view;


-- =====================================================
-- 3. DROP THE VIEWS
-- Run this section only when you want to remove the views.
-- =====================================================

DROP VIEW IF EXISTS employee_information_view;

DROP VIEW IF EXISTS department_summary_view;

DROP VIEW IF EXISTS employee_salary_view;