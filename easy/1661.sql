-- 종료 시각은 더하고 시작 시각은 빼서 기계별 총 소요 시간을 구한 뒤 프로세스 수로 나눈다
SELECT machine_id, ROUND(SUM(IF(activity_type = 'end', timestamp, -timestamp)) / COUNT(DISTINCT process_id), 3) AS processing_time
FROM Activity
GROUP BY machine_id;
