-- 이름의 첫 글자는 대문자로, 나머지는 소문자로 바꿔 이어 붙인다
SELECT user_id, CONCAT(UPPER(LEFT(name, 1)), LOWER(SUBSTRING(name, 2))) AS name
FROM Users
ORDER BY user_id;
