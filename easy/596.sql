-- 수업별로 묶어 학생이 5명 이상인 수업만 고른다
SELECT class
FROM Courses
GROUP BY class
HAVING COUNT(*) >= 5;
