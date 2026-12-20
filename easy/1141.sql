-- 2019-07-27까지 30일 동안의 기록을 날짜별로 묶고, 그날 활동한 서로 다른 사용자 수를 센다
SELECT activity_date AS day, COUNT(DISTINCT user_id) AS active_users
FROM Activity
WHERE activity_date BETWEEN '2019-06-28' AND '2019-07-27'
GROUP BY activity_date;
