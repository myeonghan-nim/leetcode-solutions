-- 작성자와 조회자가 같은 기록만 남기면 자기 글을 본 작성자이며, 같은 사람이 여러 번 볼 수 있으므로 DISTINCT로 한 번씩만 고른다
SELECT DISTINCT author_id AS id
FROM Views
WHERE author_id = viewer_id
ORDER BY id;
