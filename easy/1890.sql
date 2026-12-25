-- 2020년의 로그인만 남긴 뒤 사용자별로 가장 늦은 시각을 고른다
SELECT user_id, MAX(time_stamp) AS last_stamp
FROM Logins
WHERE YEAR(time_stamp) = 2020
GROUP BY user_id;
