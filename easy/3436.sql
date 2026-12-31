-- @ 앞은 영문자, 숫자, 밑줄만, @와 .com 사이는 영문자만 오는지 정규식으로 처음부터 끝까지 맞춰 본다. 그러면 @도 하나만 있게 된다
SELECT user_id, email
FROM Users
WHERE email REGEXP '^[A-Za-z0-9_]+@[A-Za-z]+\\.com$'
ORDER BY user_id;
