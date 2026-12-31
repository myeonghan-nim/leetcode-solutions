-- 반납하지 않은 기록만 남겨 책별로 센다. 그 수가 전체 권수와 같으면 도서관에 남은 책이 없다
SELECT b.book_id, b.title, b.author, b.genre, b.publication_year, COUNT(*) AS current_borrowers
FROM library_books b
JOIN borrowing_records r ON b.book_id = r.book_id
WHERE r.return_date IS NULL
GROUP BY b.book_id, b.title, b.author, b.genre, b.publication_year, b.total_copies
HAVING COUNT(*) = b.total_copies
ORDER BY current_borrowers DESC, b.title;
