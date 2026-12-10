-- 날짜가 건너뛸 수 있어 바로 앞 행이 아니라 정확히 하루 전 날짜의 행과 조인한 뒤, 기온이 더 높은 날만 고른다
SELECT w.id
FROM Weather w
JOIN Weather y ON DATEDIFF(w.recordDate, y.recordDate) = 1
WHERE w.temperature > y.temperature;
