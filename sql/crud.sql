-- Demonstrate INSERT, UPDATE and DELETE without changing the seeded database.
BEGIN;
INSERT INTO students VALUES (99, 'Practice Student', 'CSE', 2025);
INSERT INTO enrollments VALUES (99, 101);
INSERT INTO marks VALUES (99, 101, 70);
UPDATE marks SET score = 75 WHERE student_id = 99 AND course_id = 101;
SELECT s.name, m.score FROM students s JOIN marks m USING (student_id)
WHERE s.student_id = 99;
DELETE FROM students WHERE student_id = 99;
ROLLBACK;
