-- 판매일이 가격 기간 안에 드는 판매 기록을 붙여 총매출을 총판매량으로 나누고, 판매가 없는 상품은 LEFT JOIN과 IFNULL로 0을 돌려준다
SELECT p.product_id, IFNULL(ROUND(SUM(p.price * u.units) / SUM(u.units), 2), 0) AS average_price
FROM Prices p
LEFT JOIN UnitsSold u ON p.product_id = u.product_id AND u.purchase_date BETWEEN p.start_date AND p.end_date
GROUP BY p.product_id;
