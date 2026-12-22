SELECT
    student_name,
    SUM(price * quantity) AS total_spent
FROM orders
GROUP BY student_name
ORDER BY total_spent DESC, student_name ASC;
