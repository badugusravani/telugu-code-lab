# Canteen Orders: Total Spent per Student

Your college canteen stores every snack order in a table called `orders`:

- `order_id` (`INTEGER`)
- `student_name` (`TEXT`)
- `item_name` (`TEXT`)
- `quantity` (`INTEGER`)
- `price` (`INTEGER` — price per single item in rupees)

## Task

Write a SQL query that returns each student's total amount spent:

- Columns: `student_name`, `total_spent`
- Sort by `total_spent` **descending**, and break ties by `student_name` **ascending**.

## Edge Cases Covered in Data

- Students with multiple orders (summed together).
- Two students with the exact same total spent (tie broken alphabetically by `student_name`).
- Orders where `quantity > 1`.
