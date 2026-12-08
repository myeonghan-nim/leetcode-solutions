-- Employee를 직원(e)과 관리자(m) 두 역할로 자기 자신과 조인해, 한 행에서 직원 급여와 관리자 급여를 나란히 비교한다
SELECT e.name AS Employee
FROM Employee e
JOIN Employee m ON e.managerId = m.id
WHERE e.salary > m.salary;
