-- RED 회사와 거래한 주문의 판매원을 먼저 구하고, 그 목록에 없는 판매원을 고른다
SELECT name
FROM SalesPerson
WHERE sales_id NOT IN (
    SELECT o.sales_id
    FROM Orders o
    JOIN Company c ON o.com_id = c.com_id
    WHERE c.name = 'RED'
);
