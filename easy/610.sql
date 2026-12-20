-- 어느 두 변의 합이든 나머지 한 변보다 커야 삼각형이 되므로, 세 조건을 모두 확인한다
SELECT x, y, z,
    CASE WHEN x + y > z AND x + z > y AND y + z > x THEN 'Yes' ELSE 'No' END AS triangle
FROM Triangle;
