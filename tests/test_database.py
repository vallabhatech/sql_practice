import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from database import SQL_DIR, connect, initialize, named_queries

ROOT = Path(__file__).resolve().parents[1]


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.db = connect()
        initialize(self.db)

    def tearDown(self):
        self.db.close()

    def test_queries_execute(self):
        for name, sql in named_queries().items():
            with self.subTest(name=name):
                self.assertIsNotNone(self.db.execute(sql).description)

    def test_statistics_and_subquery(self):
        queries = named_queries()
        stats = {row[0]: row[1:] for row in self.db.execute(queries["course_statistics"])}
        self.assertEqual(stats["DBMS"], (3, 256.0, 85.33, 76.0, 92.0))
        self.assertEqual(stats["OS"], (0, None, None, None, None))
        self.assertEqual(len(self.db.execute(queries["above_course_average"]).fetchall()), 3)

    def test_joins_preserve_missing_data(self):
        queries = named_queries()
        self.assertEqual(self.db.execute(queries["students_without_enrollments"]).fetchall(), [(5, "Neha")])
        results = self.db.execute(queries["student_results"]).fetchall()
        self.assertIn(("Arjun", "DSA", None), results)
        self.assertEqual(len(self.db.execute(queries["course_student_grid"]).fetchall()), 20)

    def test_integrity(self):
        for sql in (
            "INSERT INTO enrollments VALUES (999, 101)",
            "INSERT INTO enrollments VALUES (1, 101)",
            "INSERT INTO marks VALUES (5, 101, 90)",
            "INSERT INTO marks VALUES (4, 102, 101)",
        ):
            with self.subTest(sql=sql), self.assertRaises(sqlite3.IntegrityError):
                self.db.execute(sql)

    def test_cascade(self):
        self.db.execute("DELETE FROM students WHERE student_id = 1")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM marks WHERE student_id = 1").fetchone()[0], 0)

    def test_crud_rollback(self):
        self.db.executescript((SQL_DIR / "crud.sql").read_text(encoding="utf-8"))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM students WHERE student_id = 99").fetchone()[0], 0)

    def test_cli_persistence(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "test.db")

            def run(*args):
                return subprocess.run([sys.executable, str(ROOT / "main.py"), *args],
                                      capture_output=True, text=True, cwd=ROOT, check=False)

            self.assertEqual(run("init", path).returncode, 0)
            self.assertNotEqual(run("init", path).returncode, 0)
            self.assertEqual(run("query", "--database", path, "--sql",
                                 "UPDATE students SET name = 'Anu' WHERE student_id = 1").returncode, 0)
            self.assertIn("Anu", run("query", "--database", path, "--name", "students").stdout)
            self.assertNotEqual(run("query", "--name", "missing").returncode, 0)


if __name__ == "__main__":
    unittest.main()
