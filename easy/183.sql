-- Customers를 기준으로 LEFT JOIN하면 주문이 없는 고객은 o.id가 NULL로 남으므로 그 행만 고른다
SELECT c.name AS Customers
FROM Customers c
LEFT JOIN Orders o ON c.id = o.customerId
WHERE o.id IS NULL;
