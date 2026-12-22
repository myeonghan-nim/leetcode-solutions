-- 이동 기록이 없는 사용자도 남도록 LEFT JOIN한 뒤 사용자별로 거리를 합치고, 기록이 없으면 IFNULL로 0을 돌려준다
SELECT u.name, IFNULL(SUM(r.distance), 0) AS travelled_distance
FROM Users u
LEFT JOIN Rides r ON u.id = r.user_id
GROUP BY u.id, u.name
ORDER BY travelled_distance DESC, u.name;
