"""Teacher reference. Let Alex try the exercises before reading this file."""


def get_all_products(conn):
    return conn.execute(
        "SELECT id, name, price_cents, stock FROM products ORDER BY id"
    ).fetchall()


def get_product_by_id(conn, product_id):
    return conn.execute(
        "SELECT id, name, price_cents, stock FROM products WHERE id = ?",
        (product_id,),
    ).fetchone()


def find_affordable_products(conn, max_price_cents):
    return conn.execute(
        "SELECT id, name, price_cents, stock FROM products "
        "WHERE price_cents <= ? ORDER BY id",
        (max_price_cents,),
    ).fetchall()


def add_product(conn, name, price_cents, stock):
    cursor = conn.execute(
        "INSERT INTO products (name, price_cents, stock) VALUES (?, ?, ?)",
        (name, price_cents, stock),
    )
    conn.commit()
    return cursor.lastrowid


def update_stock(conn, product_id, new_stock):
    cursor = conn.execute("UPDATE products SET stock = ? WHERE id = ?",
                          (new_stock, product_id))
    conn.commit()
    return cursor.rowcount == 1


def delete_product(conn, product_id):
    cursor = conn.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    return cursor.rowcount == 1
