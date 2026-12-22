-- 계좌별로 거래 금액을 합쳐 잔액을 구하고, 잔액이 10000을 넘는 사용자만 고른다
SELECT u.name, SUM(t.amount) AS balance
FROM Users u
JOIN Transactions t ON u.account = t.account
GROUP BY u.account, u.name
HAVING SUM(t.amount) > 10000;
