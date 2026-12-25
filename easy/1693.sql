-- 날짜와 제조사별로 묶어 서로 다른 lead_id와 partner_id의 수를 각각 센다
SELECT date_id, make_name, COUNT(DISTINCT lead_id) AS unique_leads, COUNT(DISTINCT partner_id) AS unique_partners
FROM DailySales
GROUP BY date_id, make_name;
