-- 내용의 글자 수가 15를 넘는 트윗만 고른다
SELECT tweet_id
FROM Tweets
WHERE CHAR_LENGTH(content) > 15;
