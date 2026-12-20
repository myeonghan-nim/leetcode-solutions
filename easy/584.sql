-- NULL과의 비교는 참이 되지 않으므로, 추천인이 2가 아닌 고객과 추천인이 없는 고객을 따로 조건으로 고른다
SELECT name
FROM Customer
WHERE referee_id != 2 OR referee_id IS NULL;
