import random
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "shop.db"

STATUSES = ["pending", "processing", "shipped"]


def simulate_orders(conn: sqlite3.Connection) -> None:
    client_ids = [r[0] for r in conn.execute("SELECT id FROM clients").fetchall()]
    fruit_ids  = [r[0] for r in conn.execute("SELECT id FROM fruits").fetchall()]

    num_orders = random.randint(2, 8)

    for _ in range(num_orders):
        client_id = random.choice(client_ids)
        status    = random.choice(STATUSES)

        cursor = conn.execute(
            "INSERT INTO orders (client_id, status) VALUES (?, ?)",
            (client_id, status),
        )
        order_id = cursor.lastrowid

        fruits_in_order = random.sample(fruit_ids, k=random.randint(1, min(3, len(fruit_ids))))
        for fruit_id in fruits_in_order:
            quantity = random.randint(1, 5)
            conn.execute(
                "INSERT INTO order_items (order_id, fruit_id, quantity) VALUES (?, ?, ?)",
                (order_id, fruit_id, quantity),
            )

    conn.commit()


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    simulate_orders(conn)

    print("Orders:")
    rows = conn.execute("""
        SELECT o.id, c.name, o.status, f.name, oi.quantity
        FROM orders o
        JOIN clients c ON c.id = o.client_id
        JOIN order_items oi ON oi.order_id = o.id
        JOIN fruits f ON f.id = oi.fruit_id
        ORDER BY o.id, oi.id
    """).fetchall()
    for r in rows:
        print(f"  order={r[0]} client={r[1]:<18} status={r[2]:<12} {r[4]}x {r[3]}")

    conn.close()
