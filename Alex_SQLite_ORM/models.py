"""The ORM maps Python classes to database tables.

Read this during Level 3. A model describes the table, not a single row.
An instance of a model (like Product(name="Torch", ...)) is a row-shaped object.
"""
from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)

    # One category can have many products.
    products: Mapped[list["Product"]] = relationship(back_populates="category")


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    price_cents: Mapped[int] = mapped_column(Integer, nullable=False)
    stock: Mapped[int] = mapped_column(Integer, nullable=False)

    # A foreign key points to another table's primary key.
    # None is allowed: some products have no category yet.
    category_id: Mapped[int | None] = mapped_column(
        ForeignKey("categories.id"), nullable=True
    )
    category: Mapped[Category | None] = relationship(back_populates="products")

    def __repr__(self):
        return (
            f"Product(id={self.id}, name={self.name!r}, "
            f"price_cents={self.price_cents}, stock={self.stock})"
        )
