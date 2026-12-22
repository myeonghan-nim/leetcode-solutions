-- 대회별 등록자 수를 전체 사용자 수로 나눠 백분율로 바꾸고 소수 둘째 자리까지 반올림한다
SELECT contest_id, ROUND(COUNT(*) * 100 / (SELECT COUNT(*) FROM Users), 2) AS percentage
FROM Register
GROUP BY contest_id
ORDER BY percentage DESC, contest_id;
