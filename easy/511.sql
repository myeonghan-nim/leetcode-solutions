-- 선수별로 묶어 가장 이른 접속 날짜를 고른다
SELECT player_id, MIN(event_date) AS first_login
FROM Activity
GROUP BY player_id;
