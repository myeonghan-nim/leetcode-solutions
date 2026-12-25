-- 사용자별로 묶어 팔로워 행의 수를 센다
SELECT user_id, COUNT(*) AS followers_count
FROM Followers
GROUP BY user_id
ORDER BY user_id;
