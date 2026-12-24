"""ALEX: Complete each TODO after the matching terminal lesson.

Run: python check.py 1 or python check.py 2
Use the provided conn (a sqlite3.Connection). Do not open a different database.
"""


# LEVEL 1 — Read rows with SQL.
def get_all_products(conn):
    """Return a list of (id, name, price_cents, stock) tuples, ordered by id."""
    # TODO: SELECT four columns; ORDER BY id; use fetchall().
    raise NotImplementedError


def get_product_by_id(conn, product_id):
    """Return a (id, name, price_cents, stock) tuple, or None if not found."""
    # TODO: WHERE id = ? with a one-item tuple; use fetchone().
    raise NotImplementedError


def find_affordable_products(conn, max_price_cents):
    """Return the same four-column tuples with price <= maximum, ordered by id."""
    # TODO: SELECT with WHERE and a parameter.
    raise NotImplementedError


# LEVEL 2 — Create, update and delete rows with SQL.
def add_product(conn, name, price_cents, stock):
    """Insert a product with no category, commit, and return its new id."""
    # TODO: INSERT INTO; use parameters; commit; cursor.lastrowid.
    raise NotImplementedError


def update_stock(conn, product_id, new_stock):
    """Set stock to new_stock; commit. Return True if found, False if not."""
    # TODO: UPDATE with WHERE; commit; cursor.rowcount.
    raise NotImplementedError


def delete_product(conn, product_id):
    """Delete only that product; commit. Return True if found, otherwise False."""
    # TODO: DELETE with WHERE; commit; cursor.rowcount.
    raise NotImplementedError
