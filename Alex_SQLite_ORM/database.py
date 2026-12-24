"""Small helpers for creating ORM databases and session factories."""
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session
from data import CATEGORIES, PRODUCTS
from models import Base, Category, Product


def make_engine(url="sqlite:///:memory:"):
    engine = create_engine(url)

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, _):
        dbapi_connection.execute("PRAGMA foreign_keys = ON")

    Base.metadata.create_all(engine)
    return engine


def seed(session):
    """Insert the same sample rows used in the raw SQL lessons."""
    for category_id, name in CATEGORIES:
        session.add(Category(id=category_id, name=name))
    session.flush()
    for product_id, name, price, stock, category_id in PRODUCTS:
        session.add(Product(id=product_id, name=name, price_cents=price,
                            stock=stock, category_id=category_id))
    session.commit()


def make_orm_session():
    """A new temporary SQLite database with sample data."""
    engine = make_engine()
    session = Session(engine)
    seed(session)
    return session
