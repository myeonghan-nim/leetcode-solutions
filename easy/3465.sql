-- SN, 숫자 4개, 하이픈, 숫자 4개가 이어진 곳을 찾는다. \\b는 단어의 경계라 숫자가 5개 이상 이어지면 걸러지고, 'c'는 대소문자를 구분하게 한다
SELECT product_id, product_name, description
FROM products
WHERE REGEXP_LIKE(description, '\\bSN[0-9]{4}-[0-9]{4}\\b', 'c')
ORDER BY product_id;
