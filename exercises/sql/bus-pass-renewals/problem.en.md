# Bus Pass Renewals Expiring This Month

The college transport office tracks student bus passes across two tables:

- `students(student_id, student_name, department)`
- `bus_passes(pass_id, student_id, route_name, expiry_date, status)`

Dates are stored in ISO format (`YYYY-MM-DD`). For this exercise, **"this month" is December 2026** (`2026-12-01` through `2026-12-31`).

## Task

Write a SQL query to list all **active** bus passes expiring in **December 2026**:

- Columns: `student_name`, `route_name`, `expiry_date`
- Sort by `expiry_date` **ascending**, then `student_name` **ascending**.

## Edge Cases Covered in Data

- First day (`2026-12-01`) and last day (`2026-12-31`) of December 2026 must be included.
- A pass expiring in December 2026 with `status = 'cancelled'` must be excluded.
- Passes expiring in November 2026 or January 2027 must be excluded.
