-- 판매 기록마다 product_id로 Product를 이어 붙여 상품 이름을 가져온다
SELECT p.product_name, s.year, s.price
FROM Sales s
JOIN Product p ON s.product_id = p.product_id;
