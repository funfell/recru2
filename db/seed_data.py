import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "shop.db"


def seed_data(conn: sqlite3.Connection) -> None:
    conn.executemany(
        "INSERT OR IGNORE INTO clients (id, name, email) VALUES (?, ?, ?)",
        [
            (1, "Alice Kowalski",   "alice@example.com"),
            (2, "Bob Nowak",        "bob@example.com"),
            (3, "Carol Wiśniewska", "carol@example.com"),
        ],
    )

    conn.executemany(
        "INSERT OR IGNORE INTO fruits (id, name, price, stock) VALUES (?, ?, ?, ?)",
        [
            (1, "Apple",      1.99, 100),
            (2, "Banana",     0.99,  80),
            (3, "Orange",     2.49,  60),
            (4, "Mango",      3.99,  30),
            (5, "Strawberry", 4.99,   0),
        ],
    )

    conn.commit()


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    seed_data(conn)
    conn.close()
    print("Data seeded.")
