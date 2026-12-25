-- 직원과 날짜별로 묶어 출입마다 머문 시간(out_time - in_time)을 합친다
SELECT event_day AS day, emp_id, SUM(out_time - in_time) AS total_time
FROM Employees
GROUP BY event_day, emp_id;
