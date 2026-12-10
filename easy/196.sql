-- 같은 이메일에 id가 더 작은 행이 하나라도 있으면 그 행은 지운다. 그러면 이메일마다 가장 작은 id만 남는다
DELETE p1
FROM Person p1
JOIN Person p2 ON p1.email = p2.email AND p1.id > p2.id;
