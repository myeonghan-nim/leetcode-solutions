-- 쿼리 이름별로 묶어 rating / position의 평균을 품질로, rating이 3 미만인 행의 비율을 백분율로 구한다
SELECT
    query_name,
    ROUND(AVG(rating / position), 2) AS quality,
    ROUND(AVG(rating < 3) * 100, 2) AS poor_query_percentage
FROM Queries
GROUP BY query_name;
