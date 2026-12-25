-- ID가 홀수이고 이름이 'M'으로 시작하지 않는 직원만 급여 전액을 보너스로 받고, 나머지는 0이다
SELECT employee_id, IF(employee_id % 2 = 1 AND name NOT LIKE 'M%', salary, 0) AS bonus
FROM Employees
ORDER BY employee_id;
