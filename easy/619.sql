-- 한 번만 나온 수를 먼저 모으고 그중 최댓값을 고르며, 그런 수가 없으면 MAX가 빈 집합에서 NULL을 돌려준다
SELECT MAX(num) AS num
FROM (
    SELECT num
    FROM MyNumbers
    GROUP BY num
    HAVING COUNT(*) = 1
) single_numbers;
