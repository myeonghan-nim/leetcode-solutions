-- 상품마다 가장 이른 판매일과 가장 늦은 판매일이 모두 2019년 1분기 안에 있으면 그 기간에만 팔린 상품이다
SELECT p.product_id, p.product_name
FROM Product p
JOIN Sales s ON p.product_id = s.product_id
GROUP BY p.product_id, p.product_name
HAVING MIN(s.sale_date) >= '2019-01-01' AND MAX(s.sale_date) <= '2019-03-31';
