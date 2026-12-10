-- 이메일별로 묶어 두 번 이상 나온 그룹만 남긴다
SELECT email AS Email
FROM Person
GROUP BY email
HAVING COUNT(*) > 1;
