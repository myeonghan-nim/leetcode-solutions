-- 급여가 30000 미만이면서 manager_id가 직원 테이블에 없는 직원을 고른다. 관리자가 없는(NULL) 직원은 NOT IN 비교에서 걸러진다
SELECT employee_id
FROM Employees
WHERE salary < 30000 AND manager_id NOT IN (SELECT employee_id FROM Employees)
ORDER BY employee_id;
