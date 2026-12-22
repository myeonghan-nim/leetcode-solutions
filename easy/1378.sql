-- 고유 ID가 없는 직원도 남도록 LEFT JOIN으로 붙이면 없는 쪽은 NULL로 나온다
SELECT u.unique_id, e.name
FROM Employees e
LEFT JOIN EmployeeUNI u ON e.id = u.id;
