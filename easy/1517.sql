-- 글자로 시작해 글자, 숫자, 밑줄, 마침표, 대시만 이어지다가 @leetcode.com으로 끝나는 메일만 정규식으로 고른다. 'c'로 대소문자를 구분해 대문자가 섞인 도메인을 걸러낸다
SELECT user_id, name, mail
FROM Users
WHERE REGEXP_LIKE(mail, '^[A-Za-z][A-Za-z0-9_.-]*@leetcode\\.com$', 'c');
