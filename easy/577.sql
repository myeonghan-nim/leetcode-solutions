-- 보너스가 없는 직원도 남도록 LEFT JOIN한 뒤, 보너스가 NULL이거나 1000 미만인 직원을 고른다
SELECT e.name, b.bonus
FROM Employee e
LEFT JOIN Bonus b ON e.empId = b.empId
WHERE b.bonus IS NULL OR b.bonus < 1000;
