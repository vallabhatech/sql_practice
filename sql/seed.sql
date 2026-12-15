INSERT INTO students VALUES
    (1, 'Asha', 'CSE', 2023),
    (2, 'Ravi', 'CSE', 2023),
    (3, 'Meera', 'ECE', 2024),
    (4, 'Arjun', 'CSE', 2024),
    (5, 'Neha', 'ECE', 2024);

INSERT INTO courses VALUES
    (101, 'DBMS', 'Database Systems', 4),
    (102, 'DSA', 'Data Structures', 4),
    (103, 'CN', 'Computer Networks', 3),
    (104, 'OS', 'Operating Systems', 3);

INSERT INTO enrollments VALUES
    (1, 101), (1, 102), (2, 101), (2, 102),
    (3, 101), (3, 103), (4, 102);

INSERT INTO marks VALUES
    (1, 101, 92), (1, 102, 86), (2, 101, 76),
    (2, 102, 81), (3, 101, 88), (3, 103, 67);
