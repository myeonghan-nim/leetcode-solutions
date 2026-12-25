-- 두 테이블의 ID를 UNION ALL로 모으면 양쪽에 다 있는 ID는 두 번 나오므로, 한 번만 나오는 ID가 정보가 빠진 직원이다
SELECT employee_id
FROM (
    SELECT employee_id FROM Employees
    UNION ALL
    SELECT employee_id FROM Salaries
) ids
GROUP BY employee_id
HAVING COUNT(*) = 1
ORDER BY employee_id;
