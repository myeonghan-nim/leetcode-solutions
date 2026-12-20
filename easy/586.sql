-- 고객별 주문 수를 세어 많은 순으로 정렬하고, 가장 많은 고객 한 명만 고른다
SELECT customer_number
FROM Orders
GROUP BY customer_number
ORDER BY COUNT(*) DESC
LIMIT 1;
