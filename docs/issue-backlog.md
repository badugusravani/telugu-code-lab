# Issue Backlog — 30 Ready-to-Post `good first issue` Drafts

Each issue below maps to one unique, original exercise. Contributors claim an issue by commenting; one open exercise PR per contributor at a time.

> **Common note to include when posting every issue:**
> Please write, test, and understand your own original solution using fictional data only. AI assistance is permitted only if you understand every line, test it locally, verify the Telugu wording, and disclose it honestly in the PR template.

---

## Python Track (15 Issues)

### 1. `[Exercise] python: Clean Student Name List`
- **Labels:** `good first issue`, `python`, `easy`
- **Slug:** `clean-student-names`
- **Context idea:** College exam attendance sheet has messy names with extra spaces, mixed casing, and stray tabs. Clean them into consistent Title Case.
- **Concepts:** strings, `.strip()`, `.split()`, `.title()`, loops
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/python/clean-student-names/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Original bilingual prompt; strips leading/trailing/multiple inner spaces; handles empty strings and empty list (at least 2 edge cases); 2+ hints and 1 common mistake in both languages; passes `ruff`, `validate_exercises.py`, and `pytest`.
- **Integrity note:** Contributor must write and understand their own solution.

### 2. `[Exercise] python: Filter Marks Above Cutoff`
- **Labels:** `good first issue`, `python`, `easy`
- **Slug:** `marks-above-cutoff`
- **Context idea:** EAMCET/semester practice quiz marks list — return students scoring strictly above or at/above a chosen cutoff.
- **Concepts:** lists, filtering, conditionals, comparisons
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/python/marks-above-cutoff/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Clearly specifies inclusive vs. exclusive cutoff; tests empty list, exact cutoff boundary, and no qualifying students; bilingual hints and common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 3. `[Exercise] python: Word Frequency in an Original Telugu Song Line`
- **Labels:** `good first issue`, `python`, `easy`
- **Slug:** `telugu-lyric-word-freq`
- **Context idea:** Count word frequencies in a short **original** Telugu song lyric line written by the contributor (do not copy copyrighted movie lyrics).
- **Concepts:** dictionaries, string splitting, normalization, Unicode
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/python/telugu-lyric-word-freq/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Uses an original lyric line; handles empty string, repeated words, and punctuation stripping; bilingual docs, 2+ hints, 1 common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 4. `[Exercise] python: Format Train Seat Info with Tuple Unpacking`
- **Labels:** `good first issue`, `python`, `easy`
- **Slug:** `train-seat-info`
- **Context idea:** Parse fictional train reservation records `(coach, seat_no, berth_type, passenger)` into readable boarding summaries.
- **Concepts:** tuples, tuple unpacking, f-strings
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/python/train-seat-info/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Uses fictional passenger names; tests empty list and invalid/missing fields; bilingual docs, hints, and common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 5. `[Exercise] python: College Club Membership Set Operations`
- **Labels:** `good first issue`, `python`, `easy`
- **Slug:** `college-club-members`
- **Context idea:** Compare coding club and robotics club member lists to find students in both clubs, only one club, or at least one club.
- **Concepts:** sets, intersection, union, difference
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/python/college-club-members/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Handles duplicate inputs, empty sets, and disjoint clubs; returns deterministic sorted lists or sets as documented; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 6. `[Exercise] python: Loop-Based Simple Interest & EMI Schedule`
- **Labels:** `good first issue`, `python`, `medium`
- **Slug:** `bike-loan-emi-schedule`
- **Context idea:** Compute monthly remaining balance using a loop for a fictional scooter/bike loan with fixed monthly payment and interest rate.
- **Concepts:** loops, arithmetic, rounding, validation
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/python/bike-loan-emi-schedule/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Handles 0% interest and final partial payment month; raises `ValueError` for negative principal/months; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 7. `[Exercise] python: Multiplication Table Grid with a Twist`
- **Labels:** `good first issue`, `python`, `easy`
- **Slug:** `rangoli-number-grid`
- **Context idea:** Generate an `n x n` multiplication table where multiples of a chosen number (e.g., 5) are replaced with a custom marker like `"*"` (rangoli/festival grid twist).
- **Concepts:** nested loops, modulo, lists
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/python/rangoli-number-grid/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Handles `n = 0`, `n = 1`, and negative `n` gracefully or via `ValueError`; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 8. `[Exercise] python: Parse Fictional Chai Stall CSV Sales`
- **Labels:** `good first issue`, `python`, `medium`
- **Slug:** `chai-stall-csv-sales`
- **Context idea:** Read a CSV string (or temp file path) of fictional chai/snack daily sales using Python's `csv` module and compute total revenue per item.
- **Concepts:** `csv` module, file/string I/O, dictionaries, aggregation
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/python/chai-stall-csv-sales/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Uses stdlib `csv` only; tests header-only CSV and multiple rows for same item; no real data; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 9. `[Exercise] python: Validate Voter/Driving Age Input Safely`
- **Labels:** `good first issue`, `python`, `easy`
- **Slug:** `safe-age-validator`
- **Context idea:** Parse raw string age inputs from a fictional community form using `try/except` and return clear status categories (`invalid`, `minor`, `adult`).
- **Concepts:** exception handling, `try/except`, `ValueError`, conditionals
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/python/safe-age-validator/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Handles non-numeric strings (`"abc"`), negative numbers, boundary `18`, and unrealistic ages (`> 120`); bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 10. `[Exercise] python: Convert Menu Prices with List Comprehensions`
- **Labels:** `good first issue`, `python`, `easy`
- **Slug:** `tiffin-gst-prices`
- **Context idea:** Apply GST percentage and optional rounding to a list of fictional tiffin center item prices using list comprehensions.
- **Concepts:** list comprehensions, rounding, filtering
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/python/tiffin-gst-prices/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Handles empty list, `0%` GST, and decimal rounding; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 11. `[Exercise] python: Rank Students by Marks Then Name`
- **Labels:** `good first issue`, `python`, `medium`
- **Slug:** `sort-students-rank`
- **Context idea:** Sort fictional college lab exam results by highest marks first, breaking ties alphabetically by student name (case-insensitive).
- **Concepts:** `sorted()`, `key` lambda, tuple keys
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/python/sort-students-rank/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Tests ties with mixed casing, empty list, and single student; does not mutate input list; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 12. `[Exercise] python: Sankranti Festival Countdown (Recursion)`
- **Labels:** `good first issue`, `python`, `medium`
- **Slug:** `festival-countdown-recursion`
- **Context idea:** Build a recursive function computing a factorial-style decoration combinations count or recursive countdown sequence for a fictional festival event.
- **Concepts:** recursion, base cases, `ValueError`
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/python/festival-countdown-recursion/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Clear base case (`n == 0` / `n == 1`), rejects negative numbers with `ValueError`, avoids overly deep recursion; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 13. `[Exercise] python: Library Book Due Dates & Fine Calculator`
- **Labels:** `good first issue`, `python`, `medium`
- **Slug:** `library-due-dates`
- **Context idea:** Given issue date (`YYYY-MM-DD`), allowed loan days, and return date, calculate whether a college library book is late and the total fine in rupees.
- **Concepts:** `datetime.date`, `timedelta`, ISO parsing
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/python/library-due-dates/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Handles on-time return, exact due date, leap-year/month-end dates; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 14. `[Exercise] python: Filter Fictional Telugu Movie JSON Catalog`
- **Labels:** `good first issue`, `python`, `medium`
- **Slug:** `movie-json-filter`
- **Context idea:** Parse a JSON string of **fictional** Telugu movie entries (title, year, genre, rating) and return matching titles sorted by rating.
- **Concepts:** `json.loads()`, dictionaries, filtering, sorting
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/python/movie-json-filter/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Fictional titles only; handles malformed JSON (`ValueError`) and no matching movies (`[]`); bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 15. `[Exercise] python: Simple Bank Account Class (OOP)`
- **Labels:** `good first issue`, `python`, `hard`
- **Slug:** `upi-wallet-account`
- **Context idea:** Design a `WalletAccount` class with `deposit`, `withdraw`, daily limit or minimum balance rule, and transaction history list.
- **Concepts:** OOP, classes, methods, state validation, exceptions
- **Difficulty:** `hard`
- **Exact files to create:** `exercises/python/upi-wallet-account/{metadata.json, problem.en.md, problem.te.md, starter.py, solution.py, test_solution.py}`
- **Acceptance criteria:** Handles insufficient balance, zero/negative deposit or withdrawal, and minimum balance check; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

---

## SQL Track (15 Issues)

### 16. `[Exercise] sql: Filter Delivered Grocery Orders (WHERE)`
- **Labels:** `good first issue`, `sql`, `easy`
- **Slug:** `grocery-where-filter`
- **Context idea:** Filter fictional neighborhood grocery app orders by status and minimum amount.
- **Concepts:** `WHERE`, `AND`, comparisons
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/sql/grocery-where-filter/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Includes `expected_result` in `metadata.json`; seed data tests exact boundary value and excluded statuses; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 17. `[Exercise] sql: Top Selling Bakery Items (ORDER BY + LIMIT)`
- **Labels:** `good first issue`, `sql`, `easy`
- **Slug:** `bakery-top-products`
- **Context idea:** Return the top 3 fictional bakery items by units sold with deterministic tie-breaking.
- **Concepts:** `ORDER BY`, `LIMIT`, tie-breaking
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/sql/bakery-top-products/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** `order_matters: true`; seed data includes a tie and more than 3 rows; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 18. `[Exercise] sql: Count Coaching Centers per City (COUNT + GROUP BY)`
- **Labels:** `good first issue`, `sql`, `easy`
- **Slug:** `centers-per-city`
- **Context idea:** Count how many fictional study/skill centers operate in each city (Hyderabad, Warangal, Vizag, Vijayawada, etc.).
- **Concepts:** `COUNT`, `GROUP BY`, `ORDER BY`
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/sql/centers-per-city/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Tests cities with 1 vs. multiple centers and consistent sorting; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 19. `[Exercise] sql: List Students with Enrolled Courses (JOIN)`
- **Labels:** `good first issue`, `sql`, `easy`
- **Slug:** `student-course-enrollments`
- **Context idea:** Join fictional `students`, `enrollments`, and `courses` tables to show each student's course name and branch.
- **Concepts:** `INNER JOIN`, foreign keys, table aliases
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/sql/student-course-enrollments/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Tests students with multiple courses and an unenrolled student excluded by `INNER JOIN`; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 20. `[Exercise] sql: Customers with Zero Orders (LEFT JOIN)`
- **Labels:** `good first issue`, `sql`, `easy`
- **Slug:** `inactive-tiffin-customers`
- **Context idea:** Find registered tiffin-service customers who have never placed an order.
- **Concepts:** `LEFT JOIN`, `IS NULL`
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/sql/inactive-tiffin-customers/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Seed data includes customers with multiple orders and at least 2 with zero orders; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 21. `[Exercise] sql: Popular Hostel Menu Items (HAVING)`
- **Labels:** `good first issue`, `sql`, `medium`
- **Slug:** `popular-hostel-items`
- **Context idea:** Return only fictional hostel canteen items ordered more than a specified minimum count across all students.
- **Concepts:** `GROUP BY`, `HAVING`, `COUNT`
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/sql/popular-hostel-items/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Seed data includes an item sitting right on the boundary (excluded by `>` vs included by `>=`); bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 22. `[Exercise] sql: Employees Earning Above Average (Subquery)`
- **Labels:** `good first issue`, `sql`, `medium`
- **Slug:** `above-avg-salary`
- **Context idea:** Using fictional startup employee salaries, find employees earning strictly above the company average salary.
- **Concepts:** scalar subquery, `AVG()`, `WHERE`
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/sql/above-avg-salary/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Seed data includes someone equal to the exact average (excluded by `>`); bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 23. `[Exercise] sql: Label Exam Marks into Grades (CASE WHEN)`
- **Labels:** `good first issue`, `sql`, `easy`
- **Slug:** `marks-to-grades`
- **Context idea:** Map fictional semester exam marks to letter grades (`A`, `B`, `C`, `Pass`, `Fail`) using `CASE WHEN`.
- **Concepts:** `CASE WHEN`, range boundaries
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/sql/marks-to-grades/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Seed data tests exact grade boundaries (e.g., 90, 75, 40, 39); bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 24. `[Exercise] sql: Unique Product Categories in Store (DISTINCT)`
- **Labels:** `good first issue`, `sql`, `easy`
- **Slug:** `distinct-store-categories`
- **Context idea:** List unique active product categories in alphabetical order from a fictional stationery & book shop inventory.
- **Concepts:** `DISTINCT`, `WHERE`, `ORDER BY`
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/sql/distinct-store-categories/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** `order_matters: true`; seed data has duplicate categories and at least one inactive/discontinued row; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 25. `[Exercise] sql: Search Masala & Spice Products (LIKE)`
- **Labels:** `good first issue`, `sql`, `easy`
- **Slug:** `spice-product-search`
- **Context idea:** Search fictional supermarket products containing a keyword pattern (e.g., `%Masala%`) while handling case sensitivity cleanly in SQLite.
- **Concepts:** `LIKE`, wildcards (`%`), `WHERE`
- **Difficulty:** `easy`
- **Exact files to create:** `exercises/sql/spice-product-search/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Tests prefix, suffix, and middle matches plus non-matching items; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 26. `[Exercise] sql: Latest UPI Payment per Customer (ROW_NUMBER)`
- **Labels:** `good first issue`, `sql`, `hard`
- **Slug:** `latest-upi-payment`
- **Context idea:** Find the most recent fictional UPI payment record for each customer using `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)`.
- **Concepts:** window functions, `ROW_NUMBER()`, `PARTITION BY`, CTE
- **Difficulty:** `hard`
- **Exact files to create:** `exercises/sql/latest-upi-payment/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Seed data includes multiple payments per customer and a same-day tie broken by `payment_id DESC`; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 27. `[Exercise] sql: Top Scorers per Class Section (RANK)`
- **Labels:** `good first issue`, `sql`, `hard`
- **Slug:** `section-top-scorers`
- **Context idea:** Rank fictional students inside each section (`A`, `B`, `C`) by marks using `RANK()` and keep rank 1 (including ties).
- **Concepts:** window functions, `RANK()`, `PARTITION BY`
- **Difficulty:** `hard`
- **Exact files to create:** `exercises/sql/section-top-scorers/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Seed data includes a genuine tie for 1st place in one section (explains why `RANK()` differs from `ROW_NUMBER()`); bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 28. `[Exercise] sql: Monthly Sales Totals Using a CTE`
- **Labels:** `good first issue`, `sql`, `medium`
- **Slug:** `monthly-sales-cte`
- **Context idea:** Use a `WITH` CTE to aggregate fictional mobile-recharge shop sales by `YYYY-MM` and filter months above a target revenue.
- **Concepts:** CTE (`WITH`), `strftime`, `GROUP BY`, `SUM`
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/sql/monthly-sales-cte/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Compatible with SQLite 3; tests months above, equal to, and below the target; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 29. `[Exercise] sql: Employee–Manager Pairs (Self-Join)`
- **Labels:** `good first issue`, `sql`, `medium`
- **Slug:** `employee-manager-pairs`
- **Context idea:** Query a fictional IT office `employees` table with a self-join to show each employee alongside their manager's name (showing `NULL` for the CEO/director).
- **Concepts:** self-join, `LEFT JOIN`, table aliases
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/sql/employee-manager-pairs/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Includes top-level employee with `manager_id IS NULL` and multi-level hierarchy; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.

### 30. `[Exercise] sql: Orders in the Last 30 Days (Date Functions)`
- **Labels:** `good first issue`, `sql`, `medium`
- **Slug:** `recent-30-day-orders`
- **Context idea:** Given a fixed reference date (e.g., `'2026-12-23'`) so tests stay deterministic forever, list fictional book-store orders placed in the 30 days ending on that date.
- **Concepts:** SQLite `date()`, date arithmetic, `BETWEEN`
- **Difficulty:** `medium`
- **Exact files to create:** `exercises/sql/recent-30-day-orders/{metadata.json, problem.en.md, problem.te.md, schema.sql, starter.sql, solution.sql}`
- **Acceptance criteria:** Uses fixed anchor date in prompt (not `date('now')` so CI stays deterministic); tests exact 30-day boundary and 31-day-old excluded row; bilingual docs + hints + common mistake; CI green.
- **Integrity note:** Contributor must write and understand their own solution.
