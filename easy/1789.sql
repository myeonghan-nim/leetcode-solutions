-- 주 부서로 표시된 행을 고르고, 부서가 하나뿐인 직원은 표시가 'N'이므로 그 유일한 행도 함께 고른다
SELECT employee_id, department_id
FROM Employee
WHERE primary_flag = 'Y' OR employee_id IN (SELECT employee_id FROM Employee GROUP BY employee_id HAVING COUNT(*) = 1);
