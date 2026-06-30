import pytest

from db.init_db import init_db
from db.seed_data import seed_data
from programs.simulate_orders import simulate_orders


@pytest.fixture
def conn():
    """In-memory DB with schema only, no data."""
    connection = init_db(":memory:")
    yield connection
    connection.close()


@pytest.fixture
def conn_seeded(conn):
    """In-memory DB with clients and fruits seeded."""
    seed_data(conn)
    yield conn


class TestSimulateOrders:

    def test_orders_are_created(self, conn_seeded):
        simulate_orders(conn_seeded)

        rows = conn_seeded.execute("""
            SELECT o.id, c.name, o.status, f.name, oi.quantity
            FROM orders o
            JOIN clients c ON c.id = o.client_id
            JOIN order_items oi ON oi.order_id = o.id
            JOIN fruits f ON f.id = oi.fruit_id
            ORDER BY o.id, oi.id
        """).fetchall()

        for r in rows:
            print(f"  order={r[0]} client={r[1]:<18} status={r[2]:<12} {r[4]}x {r[3]}")

        order_count = conn_seeded.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
        assert order_count > 0

    def test_second_simulate_adds_more_orders(self, conn_seeded):
        # TODO:
        # 1. Call simulate_orders — capture a snapshot of all orders from DB
        #    (hint: query orders joined with clients, order_items, fruits)
        # 2. Call simulate_orders a second time — capture another snapshot
        # 3. Print both snapshots so the difference is visible
        # 4. Assert the second snapshot contains more orders than the first
        raise NotImplementedError
