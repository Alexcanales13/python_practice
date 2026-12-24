"""Capstone: an inventory app powered by YOUR ORM exercise functions.

python shop_app.py
The default database is a persistent shop.db file next to this script.
"""
import argparse
from pathlib import Path
from sqlalchemy import select
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from database import make_engine, seed
from models import Category


def get_number(prompt, minimum=0):
    """Keep asking until the user supplies a valid integer."""
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number greater than or equal to {minimum}.")


def show_products(products):
    print("\n ID | Product              | Price      | Stock | Category")
    print("-" * 72)
    for product in products:
        category = product.category.name if product.category else "-"
        print(f"{product.id:>3} | {product.name:<20} | ${product.price_cents / 100:>9.2f} | {product.stock:>5} | {category}")
    if not products:
        print("(No matching products)")


def show_categories(session):
    print("\nCategories")
    for category in session.scalars(select(Category).order_by(Category.id)).all():
        print(f"{category.id}. {category.name}")


def ask_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Name cannot be empty.")


MENU = """
=== ALEX'S GAME SHOP ===
1. View all products
2. Find affordable products
3. Add a product
4. Set product stock
5. Delete a product
6. Create a category
7. Assign a product to a category
8. View products by category
9. Sell a product
0. Exit
"""


def handle_choice(choice, session, app):
    if choice == "1":
        show_products(app.list_products(session))
    elif choice == "2":
        price = get_number("Maximum price (in cents): ")
        show_products(app.affordable_products(session, price))
    elif choice == "3":
        name = ask_name("Product name: ")
        price = get_number("Price (in cents): ")
        stock = get_number("Stock: ")
        print("Created product ID:", app.create_product(session, name, price, stock))
    elif choice == "4":
        product_id = get_number("Product ID: ", 1)
        stock = get_number("New stock: ")
        print("Updated." if app.set_stock(session, product_id, stock) else "Product not found.")
    elif choice == "5":
        product_id = get_number("Product ID: ", 1)
        if input("Delete this product? (y/N): ").lower().strip() == "y":
            print("Deleted." if app.remove_product(session, product_id) else "Product not found.")
        else:
            print("Cancelled.")
    elif choice == "6":
        name = ask_name("Category name: ")
        print("Created category ID:", app.create_category(session, name))
    elif choice == "7":
        show_categories(session)
        product_id = get_number("Product ID: ", 1)
        category_id = get_number("Category ID: ", 1)
        print("Assigned." if app.assign_category(session, product_id, category_id) else "Product or category not found.")
    elif choice == "8":
        show_categories(session)
        category_id = get_number("Category ID: ", 1)
        show_products(app.products_in_category(session, category_id))
    elif choice == "9":
        product_id = get_number("Product ID: ", 1)
        quantity = get_number("Quantity: ", 1)
        print("Sale successful!" if app.sell_product(session, product_id, quantity) else "Sale rejected.")
    else:
        print("Unknown option. Choose 0 through 9.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path(__file__).with_name("shop.db"))
    parser.add_argument("--solutions", action="store_true", help="Teacher demo using reference code")
    args = parser.parse_args()
    if args.solutions:
        from teacher import orm_solutions as app
    else:
        import orm_exercises as app

    db_path = args.db.resolve()
    first_run = not db_path.exists()
    engine = make_engine(URL.create("sqlite", database=str(db_path)))
    if first_run:
        with Session(engine) as session:
            seed(session)
    print("Database:", db_path)
    print("Complete Levels 3-7 in orm_exercises.py before using every menu option.")
    try:
        while True:
            print(MENU)
            choice = input("Choose: ").strip()
            if choice == "0":
                print("Inventory saved. See you next time!")
                break
            with Session(engine) as session:
                try:
                    handle_choice(choice, session, app)
                except NotImplementedError:
                    session.rollback()
                    print("This function is not finished yet. Complete the matching ORM exercise.")
                except SQLAlchemyError as exc:
                    session.rollback()
                    print("Database error:", exc)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
