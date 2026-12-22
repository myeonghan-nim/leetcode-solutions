-- 방문에 거래를 LEFT JOIN해 거래가 붙지 않은 방문만 남기고, 고객별로 그런 방문 횟수를 센다
SELECT v.customer_id, COUNT(*) AS count_no_trans
FROM Visits v
LEFT JOIN Transactions t ON v.visit_id = t.visit_id
WHERE t.transaction_id IS NULL
GROUP BY v.customer_id;
