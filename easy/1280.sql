-- 학생과 과목의 모든 조합을 CROSS JOIN으로 만든 뒤 응시 기록을 LEFT JOIN으로 붙여, 응시하지 않은 조합도 0으로 센다
SELECT s.student_id, s.student_name, sub.subject_name, COUNT(e.student_id) AS attended_exams
FROM Students s
CROSS JOIN Subjects sub
LEFT JOIN Examinations e ON s.student_id = e.student_id AND sub.subject_name = e.subject_name
GROUP BY s.student_id, s.student_name, sub.subject_name
ORDER BY s.student_id, sub.subject_name;
