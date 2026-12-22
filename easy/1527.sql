-- 코드가 공백으로 나뉘어 있으므로 conditions가 DIAB1로 시작하거나 공백 바로 뒤에 DIAB1이 오는 환자를 고른다
SELECT patient_id, patient_name, conditions
FROM Patients
WHERE conditions LIKE 'DIAB1%' OR conditions LIKE '% DIAB1%';
