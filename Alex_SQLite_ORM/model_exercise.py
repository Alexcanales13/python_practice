"""Level 3: Define your own ORM model.

The Product and Category models are complete in models.py.
Now finish the Customer class. It uses a separate Base so the other
exercises still work while you learn to define tables.
"""
from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # TODO 1: Add a mapped string column 'name' (not nullable).
    # TODO 2: Add a mapped string column 'email' (not nullable).
    # Hint: Look at Product.name in models.py.
