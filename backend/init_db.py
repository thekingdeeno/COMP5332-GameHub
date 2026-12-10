from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "gamehub.db"


def run_script(connection: sqlite3.Connection, path: Path) -> None:
    connection.executescript(path.read_text(encoding="utf-8"))


def main() -> None:
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        run_script(connection, BASE_DIR / "schema.sql")
        run_script(connection, BASE_DIR / "seed.sql")
        connection.commit()

    print(f"Created and seeded database: {DATABASE_PATH}")


if __name__ == "__main__":
    main()
