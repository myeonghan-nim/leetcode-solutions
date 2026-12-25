-- 직원 테이블을 자기 자신과 JOIN해 관리자마다 직속 부하를 붙이고, 부하의 수와 반올림한 평균 나이를 구한다
SELECT m.employee_id, m.name, COUNT(*) AS reports_count, ROUND(AVG(e.age)) AS average_age
FROM Employees m
JOIN Employees e ON e.reports_to = m.employee_id
GROUP BY m.employee_id, m.name
ORDER BY m.employee_id;
