-- Person을 기준으로 LEFT JOIN하면 주소가 없는 사람도 남고, 그 사람의 city와 state는 NULL로 채워진다
SELECT p.firstName, p.lastName, a.city, a.state
FROM Person p
LEFT JOIN Address a ON p.personId = a.personId;
