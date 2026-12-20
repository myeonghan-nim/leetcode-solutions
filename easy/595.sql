-- 면적이 300만 이상이거나 인구가 2500만 이상인 나라를 큰 나라로 고른다
SELECT name, population, area
FROM World
WHERE area >= 3000000 OR population >= 25000000;
