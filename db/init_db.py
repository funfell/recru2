import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "shop.db"


def init_db(db_path: Path | str = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    _create_tables(conn)
    conn.commit()
    return conn


def _create_tables(conn: sqlite3.Connection) -> None:
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS clients (
            id     INTEGER PRIMARY KEY,
            name   TEXT    NOT NULL,
            email  TEXT    NOT NULL UNIQUE
        );

        CREATE TABLE IF NOT EXISTS fruits (
            id     INTEGER PRIMARY KEY,
            name   TEXT    NOT NULL,
            price  REAL    NOT NULL,
            stock  INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS orders (
            id          INTEGER PRIMARY KEY,
            client_id   INTEGER NOT NULL REFERENCES clients(id),
            status      TEXT    NOT NULL DEFAULT 'pending',
            created_at  TEXT    NOT NULL DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS order_items (
            id         INTEGER PRIMARY KEY,
            order_id   INTEGER NOT NULL REFERENCES orders(id),
            fruit_id   INTEGER NOT NULL REFERENCES fruits(id),
            quantity   INTEGER NOT NULL
        );
    """)


if __name__ == "__main__":
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = init_db()
    conn.close()
    print(f"DB created: {DB_PATH}")
