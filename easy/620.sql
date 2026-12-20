-- id가 홀수이고 설명이 'boring'이 아닌 영화를 평점이 높은 순으로 고른다
SELECT *
FROM Cinema
WHERE id % 2 = 1 AND description != 'boring'
ORDER BY rating DESC;
