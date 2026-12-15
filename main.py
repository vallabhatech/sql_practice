"""Command-line interface for the student database."""
import argparse
import sqlite3
import sys
from pathlib import Path

from database import SQL_DIR, connect, initialize, named_queries


def display(cursor):
    if cursor.description is None:
        print(f"Rows affected: {cursor.rowcount}")
        return
    print(" | ".join(column[0] for column in cursor.description))
    for row in cursor:
        print(" | ".join("NULL" if value is None else str(value) for value in row))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="Create a new seeded database")
    init.add_argument("database", type=Path)
    commands.add_parser("list", help="List named queries")
    query = commands.add_parser("query", help="Run a named query or SQL statement")
    source = query.add_mutually_exclusive_group(required=True)
    source.add_argument("--name")
    source.add_argument("--sql")
    query.add_argument("--database", type=Path, help="Existing database; default is an in-memory sample")
    commands.add_parser("demo", help="Run all sample queries and the CRUD demonstration")
    args = parser.parse_args()
    queries = named_queries()
    connection = None
    try:
        if args.command == "list":
            print("\n".join(queries))
            return 0
        if args.command == "init":
            # Exclusive creation prevents overwriting an existing database.
            with args.database.open("xb"):
                pass
            connection = connect(args.database)
            try:
                initialize(connection)
            except Exception:
                connection.close()
                connection = None
                args.database.unlink()
                raise
            print(f"Created {args.database}")
            return 0
        path = getattr(args, "database", None)
        if path and not path.is_file():
            raise FileNotFoundError(f"Database does not exist: {path}")
        connection = connect(path or ":memory:")
        if not path:
            initialize(connection)
        if args.command == "demo":
            for name, sql in queries.items():
                print(f"\n{name}")
                display(connection.execute(sql))
            print("\nCRUD demonstration")
            statement = ""
            for line in (SQL_DIR / "crud.sql").read_text(encoding="utf-8").splitlines(keepends=True):
                statement += line
                if sqlite3.complete_statement(statement):
                    cursor = connection.execute(statement)
                    if cursor.description:
                        display(cursor)
                    statement = ""
        else:
            if args.name and args.name not in queries:
                raise ValueError(f"Unknown query: {args.name}")
            sql = queries[args.name] if args.name else args.sql
            with connection:
                display(connection.execute(sql))
        return 0
    except (sqlite3.Error, OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    sys.exit(main())
