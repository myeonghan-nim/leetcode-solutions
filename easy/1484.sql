-- 날짜별로 묶어 서로 다른 상품 수를 세고, GROUP_CONCAT으로 상품 이름을 중복 없이 사전순으로 쉼표로 이어 붙인다
SELECT
    sell_date,
    COUNT(DISTINCT product) AS num_sold,
    GROUP_CONCAT(DISTINCT product ORDER BY product) AS products
FROM Activities
GROUP BY sell_date
ORDER BY sell_date;
