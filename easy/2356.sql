-- 선생님별로 묶어 서로 다른 과목의 수를 센다. 같은 과목을 여러 학과에서 가르칠 수 있어 DISTINCT가 필요하다
SELECT teacher_id, COUNT(DISTINCT subject_id) AS cnt
FROM Teacher
GROUP BY teacher_id;
