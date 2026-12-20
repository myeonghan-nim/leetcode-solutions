-- 배우와 감독의 쌍으로 묶어 함께한 기록이 세 번 이상인 쌍만 남긴다
SELECT actor_id, director_id
FROM ActorDirector
GROUP BY actor_id, director_id
HAVING COUNT(*) >= 3;
