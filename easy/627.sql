-- 한 번의 UPDATE 안에서 CASE로 'm'은 'f'로, 'f'는 'm'으로 바꿔 쓴다
UPDATE Salary
SET sex = CASE sex WHEN 'm' THEN 'f' ELSE 'm' END;
