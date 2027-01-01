-- 사용자별로 묶어 프롬프트 수와 평균 토큰을 구한다. 평균보다 큰 프롬프트가 하나라도 있다는 것은 최댓값이 평균보다 크다는 것과 같다
SELECT user_id, COUNT(*) AS prompt_count, ROUND(AVG(tokens), 2) AS avg_tokens
FROM prompts
GROUP BY user_id
HAVING COUNT(*) >= 3 AND MAX(tokens) > AVG(tokens)
ORDER BY avg_tokens DESC, user_id;
