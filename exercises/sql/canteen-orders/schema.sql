CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    student_name TEXT NOT NULL,
    item_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price INTEGER NOT NULL
);

INSERT INTO orders (order_id, student_name, item_name, quantity, price) VALUES
    (1, 'Anil', 'Idli', 2, 30),
    (2, 'Divya', 'Masala Dosa', 2, 60),
    (3, 'Kiran', 'Puri', 3, 40),
    (4, 'Anil', 'Tea', 3, 20),
    (5, 'Divya', 'Vada', 2, 35),
    (6, 'Suresh', 'Upma', 1, 50);
