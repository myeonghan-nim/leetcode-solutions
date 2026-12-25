-- 저지방이면서 재활용 가능한 상품만 고른다
SELECT product_id
FROM Products
WHERE low_fats = 'Y' AND recyclable = 'Y';
