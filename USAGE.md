# Student Database Management System

The project uses SQLite and Python 3.10 or newer. Runtime dependencies are included with Python. Each student can enroll in multiple courses and have one final mark per enrollment. Missing marks represent ungraded enrollments. Scores range from 0 to 100.

## Run

From the repository root:

```sh
python3 main.py demo
python3 main.py list
python3 main.py query --name course_statistics
python3 main.py init student.db
python3 main.py query --database student.db --name student_results
python3 main.py query --database student.db --sql "UPDATE marks SET score = 90 WHERE student_id = 1 AND course_id = 101"
```

On Windows, use `python` instead of `python3` if needed. Without `--database`, queries use a fresh in-memory sample. With a database path, changes persist. Initialization refuses to overwrite an existing file.

## SQL practice

- `sql/schema.sql` defines tables, keys, checks and cascading deletes.
- `sql/seed.sql` supplies sample students, courses, enrollments and marks.
- `sql/queries.sql` contains filtering, ordering, grouping, HAVING, aggregate functions, inner, left, self and cross joins, and a correlated subquery.
- `sql/crud.sql` demonstrates INSERT, SELECT, UPDATE and DELETE in a transaction that rolls back.

The CLI accepts a single SQL statement with `--sql`. Use a SQLite client to run SQL scripts directly. Use trusted SQL only.

## Verify

```sh
python3 -m pip install -r requirements-dev.txt
python3 -m compileall -q database.py main.py tests
python3 -m ruff check .
python3 -m mypy database.py main.py tests
python3 -m unittest discover -s tests -v
python3 main.py demo
```
