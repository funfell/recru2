# Fruit Shop — Coding Task

## Project structure

| Path | Description |
|------|-------------|
| `db/init_db.py` | Creates DB schema |
| `db/seed_data.py` | Seeds clients and fruits |
| `programs/simulate_orders.py` | Generates random orders |
| `tests/test_orders.py` | Test suite — one stub for you to implement |

## Setup

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
```

### Windows

```bat
python -m venv .venv
.venv\Scripts\activate
pip install pytest
```

## Initialize the database

### Linux / macOS

```bash
python -m db.init_db
python -m db.seed_data
```

### Windows

```bat
python -m db.init_db
python -m db.seed_data
```

## Simulate orders

```bash
python -m programs.simulate_orders
```

## Run tests

```bash
# all tests
pytest tests/

# single test by name
pytest tests/ -k test_orders_are_created

# show print() output
pytest tests/ -s
```

## Schema

```
clients → orders → order_items → fruits
```

| Table | Key columns |
|-------|-------------|
| `clients` | id, name, email |
| `fruits` | id, name, price, stock |
| `orders` | id, client_id, status, created_at |
| `order_items` | id, order_id, fruit_id, quantity |

Status flow: `pending` → `processing` → `shipped`

## Your task

Implement the test stub in `tests/test_orders.py` marked with `# TODO`.

Each step is described in the comments. Follow the pattern of the existing test above it.
