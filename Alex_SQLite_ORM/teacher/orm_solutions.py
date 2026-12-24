"""Teacher reference. These are illustrative solutions, not the only answers."""
from sqlalchemy import select
from models import Category, Product


def build_product(name, price_cents, stock):
    return Product(name=name, price_cents=price_cents, stock=stock)


def get_product(session, product_id):
    return session.get(Product, product_id)


def list_products(session):
    return session.scalars(select(Product).order_by(Product.id)).all()


def affordable_products(session, max_price_cents):
    statement = (select(Product)
                 .where(Product.price_cents <= max_price_cents)
                 .order_by(Product.id))
    return session.scalars(statement).all()


def in_stock_products(session):
    return session.scalars(
        select(Product).where(Product.stock > 0).order_by(Product.id)
    ).all()


def create_product(session, name, price_cents, stock):
    product = Product(name=name, price_cents=price_cents, stock=stock)
    session.add(product)
    session.commit()
    return product.id


def set_stock(session, product_id, new_stock):
    product = session.get(Product, product_id)
    if product is None:
        return False
    product.stock = new_stock
    session.commit()
    return True


def remove_product(session, product_id):
    product = session.get(Product, product_id)
    if product is None:
        return False
    session.delete(product)
    session.commit()
    return True


def create_category(session, name):
    category = Category(name=name)
    session.add(category)
    session.commit()
    return category.id


def assign_category(session, product_id, category_id):
    product = session.get(Product, product_id)
    category = session.get(Category, category_id)
    if product is None or category is None:
        return False
    product.category = category
    session.commit()
    return True


def products_in_category(session, category_id):
    return session.scalars(
        select(Product).where(Product.category_id == category_id)
        .order_by(Product.id)
    ).all()


def sell_product(session, product_id, quantity):
    product = session.get(Product, product_id)
    if product is None or quantity <= 0 or quantity > product.stock:
        return False
    product.stock -= quantity
    session.commit()
    return True
