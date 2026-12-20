-- 프로젝트마다 참여한 직원의 경력 연수를 이어 붙여 평균을 내고 소수 둘째 자리까지 반올림한다
SELECT p.project_id, ROUND(AVG(e.experience_years), 2) AS average_years
FROM Project p
JOIN Employee e ON p.employee_id = e.employee_id
GROUP BY p.project_id;
