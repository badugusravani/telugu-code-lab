CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    student_name TEXT NOT NULL,
    department TEXT NOT NULL
);

CREATE TABLE bus_passes (
    pass_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    route_name TEXT NOT NULL,
    expiry_date TEXT NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);

INSERT INTO students (student_id, student_name, department) VALUES
    (1, 'Meena', 'CSE'),
    (2, 'Ramesh', 'ECE'),
    (3, 'Kavya', 'IT'),
    (4, 'Vikram', 'MECH'),
    (5, 'Priya', 'CSE'),
    (6, 'Harsha', 'EEE');

INSERT INTO bus_passes (pass_id, student_id, route_name, expiry_date, status) VALUES
    (101, 1, 'Secunderabad - JNTU', '2026-12-01', 'active'),
    (102, 2, 'Koti - LB Nagar', '2026-12-18', 'active'),
    (103, 3, 'Ameerpet - Hitech City', '2026-12-31', 'active'),
    (104, 4, 'Dilsukhnagar - Uppal', '2026-12-15', 'cancelled'),
    (105, 5, 'KPHB - Gachibowli', '2026-11-30', 'active'),
    (106, 6, 'Begumpet - Miyapur', '2027-01-01', 'active');
