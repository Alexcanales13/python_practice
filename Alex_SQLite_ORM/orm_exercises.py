"""ALEX: Complete the SQLAlchemy 2.x ORM tasks after Levels 3–7.

Run: python check.py 3  (then 4, 5, 6, 7)
Use the supplied session. Do not use raw SQL in these functions.
You may read models.py for the Product and Category classes.
"""
from sqlalchemy import select
from models import Category, Product


# LEVEL 3 — Models, objects and sessions.
def build_product(name, price_cents, stock):
    """Return a new Product object. Do not save it to a database yet."""
    # TODO: Create a Product using keyword arguments.
    raise NotImplementedError


def get_product(session, product_id):
    """Return a Product object by primary key, or None if it doesn't exist."""
    # TODO: Use session.get().
    raise NotImplementedError


# LEVEL 4 — ORM SELECT and WHERE.
def list_products(session):
    """Return a list of Product objects ordered by id."""
    # TODO: select(Product).order_by(Product.id); session.scalars(...).all().
    raise NotImplementedError


def affordable_products(session, max_price_cents):
    """Return Product objects priced at or below maximum, ordered by id."""
    # TODO: Add .where() to a SELECT statement.
    raise NotImplementedError


def in_stock_products(session):
    """Return Product objects with stock > 0, ordered by id."""
    # TODO: Filter by Product.stock.
    raise NotImplementedError


# LEVEL 5 — ORM Create, Update and Delete.
def create_product(session, name, price_cents, stock):
    """Insert a Product with no category; commit; return the new id."""
    # TODO: Construct Product, session.add(), session.commit().
    raise NotImplementedError


def set_stock(session, product_id, new_stock):
    """Set a product's stock and commit. Return True if found, else False."""
    # TODO: Look up the object; set its attribute; commit.
    raise NotImplementedError


def remove_product(session, product_id):
    """Delete one Product and commit. Return True if found, else False."""
    # TODO: Look up the object; session.delete(); commit.
    raise NotImplementedError


# LEVEL 6 — Foreign keys and relationships.
def create_category(session, name):
    """Insert a Category, commit, and return its new id."""
    # TODO: Create/add/commit a Category object.
    raise NotImplementedError


def assign_category(session, product_id, category_id):
    """Assign an existing Category to an existing Product, then commit.
    Return False if either record doesn't exist, otherwise True.
    """
    # TODO: Look up both objects and set product.category = category.
    raise NotImplementedError


def products_in_category(session, category_id):
    """Return Product objects in that category, ordered by id.
    Return an empty list if the category doesn't exist.
    """
    # TODO: Use Product.category_id or Category.products.
    raise NotImplementedError


# LEVEL 7 — Put the skills together.
def sell_product(session, product_id, quantity):
    """Reduce stock by quantity, committing only a valid sale.

    Return True on success. Return False for a missing product, a quantity
    <= 0, or a quantity greater than current stock. Failed sales must not
    change the product's stock.
    """
    # TODO: Read, validate, update, commit.
    raise NotImplementedError
