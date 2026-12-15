-- name: students
SELECT * FROM students ORDER BY student_id;

-- name: high_scores
SELECT s.name, c.code, m.score
FROM marks m JOIN students s USING (student_id)
JOIN courses c USING (course_id)
WHERE m.score >= 85 ORDER BY m.score DESC, s.name;

-- name: course_statistics
SELECT c.code, COUNT(m.score) AS graded_count, SUM(m.score) AS total,
       ROUND(AVG(m.score), 2) AS average, MIN(m.score) AS lowest, MAX(m.score) AS highest
FROM courses c LEFT JOIN marks m USING (course_id)
GROUP BY c.course_id, c.code ORDER BY c.code;

-- name: popular_courses
SELECT c.code, COUNT(e.student_id) AS enrolled
FROM courses c JOIN enrollments e USING (course_id)
GROUP BY c.course_id, c.code HAVING COUNT(e.student_id) >= 2
ORDER BY enrolled DESC, c.code;

-- name: student_results
SELECT s.name, c.code, m.score
FROM students s JOIN enrollments e USING (student_id)
JOIN courses c USING (course_id)
LEFT JOIN marks m ON m.student_id = e.student_id AND m.course_id = e.course_id
ORDER BY s.student_id, c.code;

-- name: students_without_enrollments
SELECT s.student_id, s.name FROM students s
LEFT JOIN enrollments e USING (student_id)
WHERE e.student_id IS NULL ORDER BY s.student_id;

-- name: above_course_average
SELECT s.name, c.code, m.score FROM marks m
JOIN students s USING (student_id) JOIN courses c USING (course_id)
WHERE m.score > (SELECT AVG(m2.score) FROM marks m2 WHERE m2.course_id = m.course_id)
ORDER BY c.code, m.score DESC;

-- name: course_catalog
-- Reverse the usual join order to retain every course.
SELECT c.code, e.student_id FROM courses c
LEFT JOIN enrollments e USING (course_id)
ORDER BY c.code, e.student_id;

-- name: student_pairs
-- Self join students in the same department without duplicate pairs.
SELECT a.name AS first_student, b.name AS second_student
FROM students a JOIN students b ON a.department = b.department
AND a.student_id < b.student_id ORDER BY a.student_id, b.student_id;

-- name: course_student_grid
-- CROSS JOIN lists every possible student/course combination.
SELECT s.name, c.code FROM students s CROSS JOIN courses c
ORDER BY s.student_id, c.course_id;
