"""Interactive terminal lesson: Python + SQLite + SQLAlchemy.

python lesson.py       Interactive menu
python lesson.py 2     Open Level 2 directly
python lesson.py --all Print all lessons without pauses (review mode)

Every lesson uses a fresh, temporary database. Your exercises are separate.
"""
import argparse
import sqlite3
from contextlib import closing
import textwrap
from data import make_sql_db

INTERACTIVE = True


def heading(level, title, goal):
    print("\n" + "=" * 72)
    print(f"LEVEL {level} | {title}")
    print(goal)
    print("=" * 72)


def code(source):
    print("\nPYTHON EXAMPLE")
    print("-" * 72)
    print(textwrap.dedent(source).strip())
    print("-" * 72)


def question(prompt, accepted, explanation):
    print("\nQUICK CHECK:", prompt)
    if INTERACTIVE:
        answer = input("Your answer (Enter to reveal): ").strip().lower()
        if answer:
            print("Correct!" if answer in accepted else "Let's review...")
    print("Answer:", explanation)


def task(level, file, directions):
    print("\nYOUR TURN")
    print(textwrap.dedent(directions).strip())
    print(f"Open {file}, then run: python check.py {level}")


def print_rows(rows):
    print("RESULT:")
    for row in rows:
        print(" ", row)


def level1():
    heading(1, "Python talks to SQLite", "Read database rows with Python.")
    print("""
A DATABASE stores information. A TABLE organizes it into rows and columns.
A primary key (id) uniquely identifies a row. SQLite is built into Python.

Game Shop: products
id  name             price_cents  stock  category_id
1   Health Potion    500          10     1
2   Iron Sword       2500         3      2
3   Mana Potion      750          0      1
4   Wooden Shield    1500         4      2
5   Torch            300          8      NULL

500 cents = $5.00. Prices use integers to avoid rounding problems.
""")
    print("First, here is how to open a database and create a table from Python.")
    code("""
        import sqlite3

        # :memory: creates a temporary database; shop.db creates a file.
        conn = sqlite3.connect(":memory:")
        conn.execute("CREATE TABLE players (id INTEGER PRIMARY KEY, name TEXT)")
        conn.execute("INSERT INTO players (name) VALUES (?)", ("Alex",))
        conn.commit()
        print(conn.execute("SELECT * FROM players").fetchall())
        conn.close()
    """)
    with closing(sqlite3.connect(":memory:")) as small_db:
        small_db.execute("CREATE TABLE players (id INTEGER PRIMARY KEY, name TEXT)")
        small_db.execute("INSERT INTO players (name) VALUES (?)", ("Alex",))
        small_db.commit()
        print("RESULT:", small_db.execute("SELECT * FROM players").fetchall())
    print("\nNow use the prepared Game Shop database with five sample products.")
    code("""
        # sqlite3.connect("shop.db") opens a persistent SQLite file.
        # The prepared lesson database already has its tables and rows:
        from data import make_sql_db
        conn = make_sql_db()
        # A connection lets Python talk to the database.
        cursor = conn.execute("SELECT id, name FROM products ORDER BY id")
        rows = cursor.fetchall()
        for row in rows:
            print(row)
    """)
    with closing(make_sql_db()) as conn:
        print_rows(conn.execute("SELECT id, name FROM products ORDER BY id").fetchall())
        print("\nfetchall() returns a list of tuples. fetchone() returns one tuple or None.")
        code("""
            product_id = 2
            row = conn.execute(
                "SELECT name, stock FROM products WHERE id = ?",
                (product_id,)
            ).fetchone()
            print(row)
        """)
        print("RESULT:", conn.execute("SELECT name, stock FROM products WHERE id = ?", (2,)).fetchone())
        print("The ? placeholder is filled by SQLite. Use it instead of combining user input with SQL strings.")
        print("The comma in (product_id,) makes it a one-element tuple.")
        question("What SQL keyword filters rows? SELECT or WHERE?",
                 {"where"}, "WHERE. SELECT chooses columns; WHERE filters rows.")
        code("""
            rows = conn.execute(
                "SELECT name FROM products WHERE stock > ? ORDER BY id",
                (0,)
            ).fetchall()
            print(rows)
        """)
        print("RESULT:", conn.execute("SELECT name FROM products WHERE stock > ? ORDER BY id", (0,)).fetchall())
        if INTERACTIVE:
            print("\nTry a SELECT query yourself (or press Enter to skip).")
            query = input("SQL> ").strip()
            if query:
                if query.lower().startswith("select "):
                    try:
                        print_rows(conn.execute(query).fetchall())
                    except Exception as exc:
                        print("SQLite says:", exc)
                else:
                    print("This playground only accepts SELECT statements.")
    task(1, "sql_exercises.py", """
        Complete get_all_products, get_product_by_id and find_affordable_products.
        Return data instead of just printing it. Remember ORDER BY and ? parameters.
    """)


def level2():
    heading(2, "CRUD with SQL", "Create, read, update and delete records.")
    print("CRUD = Create (INSERT), Read (SELECT), Update (UPDATE), Delete (DELETE).")
    with closing(make_sql_db()) as conn:
        code("""
            cursor = conn.execute(
                "INSERT INTO products (name, price_cents, stock) VALUES (?, ?, ?)",
                ("Magic Ring", 1200, 2)
            )
            conn.commit()
            new_id = cursor.lastrowid
            print(new_id)
        """)
        cursor = conn.execute("INSERT INTO products (name, price_cents, stock) VALUES (?, ?, ?)",
                              ("Magic Ring", 1200, 2))
        conn.commit()
        new_id = cursor.lastrowid
        print("RESULT:", new_id, conn.execute("SELECT name, stock FROM products WHERE id = ?", (new_id,)).fetchone())
        print("commit() saves changes. lastrowid tells you the generated primary key.")
        code("""
            cursor = conn.execute(
                "UPDATE products SET stock = ? WHERE id = ?",
                (7, new_id)
            )
            conn.commit()
            print(cursor.rowcount)
        """)
        cursor = conn.execute("UPDATE products SET stock = ? WHERE id = ?", (7, new_id))
        conn.commit()
        print("RESULT: rows updated =", cursor.rowcount)
        print("New stock:", conn.execute("SELECT stock FROM products WHERE id = ?", (new_id,)).fetchone()[0])
        question("Which keyword keeps UPDATE from changing every product?",
                 {"where"}, "WHERE. Without it, every row can be changed.")
        code("""
            cursor = conn.execute("DELETE FROM products WHERE id = ?", (new_id,))
            conn.commit()
            print(cursor.rowcount)
            # A missing id affects 0 rows; an existing id affects 1.
        """)
        cursor = conn.execute("DELETE FROM products WHERE id = ?", (new_id,))
        conn.commit()
        print("RESULT: rows deleted =", cursor.rowcount)
        code("""
            conn.execute("UPDATE products SET stock = ? WHERE id = ?", (99, 1))
            conn.rollback()
            # Rollback cancels changes not yet committed.
        """)
        conn.execute("UPDATE products SET stock = ? WHERE id = ?", (99, 1))
        conn.rollback()
        print("RESULT: original stock remains", conn.execute("SELECT stock FROM products WHERE id = 1").fetchone()[0])
    task(2, "sql_exercises.py", """
        Complete add_product, update_stock and delete_product.
        Put WHERE in UPDATE and DELETE. Return True/False using rowcount.
        Commit a successful write so the change persists.
    """)


def level3():
    from sqlalchemy import create_engine
    from sqlalchemy.orm import Session
    from database import make_orm_session
    from models import Base, Product
    heading(3, "Meet the ORM", "Map Python classes and objects to database tables.")
    print("""
ORM = Object-Relational Mapping.

Without an ORM: read a tuple like (2, "Iron Sword", 2500, 3).
With an ORM: read a Product object and access product.name.

SQLAlchemy is a Python library that generates SQL for you. SQLite is still
the database! ORM does not replace SQL; it gives you a Python interface.

Database concept        Python ORM concept
Table                   Class (Product)
Row                     Object (a Product instance)
Column                  Attribute (product.name)
Primary key             Product.id
Connection/transaction  Engine and Session (different roles)

The Engine manages database connections and SQL execution.
The Session tracks objects and database changes in a transaction.
""")
    print("How do we connect SQLAlchemy to SQLite and create the tables?")
    code("""
        from sqlalchemy import create_engine
        from sqlalchemy.orm import Session
        from models import Base, Product

        engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(engine)

        with Session(engine) as session:
            print(session.get(Product, 1))  # No rows inserted yet.
    """)
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as empty_session:
        print("RESULT:", empty_session.get(Product, 1))
    engine.dispose()
    print("create_all() creates missing tables from your mapped classes; it does not migrate existing tables.")
    print("The with block closes the session when you leave it. It does not auto-commit writes.")
    print("Open models.py. Read the Product class, then compare:")
    code("""
        class Product(Base):
            __tablename__ = "products"
            id: Mapped[int] = mapped_column(Integer, primary_key=True)
            name: Mapped[str] = mapped_column(String, nullable=False)
            # More mapped columns appear in models.py.
    """)
    print("Mapped[int] describes the Python attribute type. mapped_column() configures the database column.")
    with make_orm_session() as session:
        code("""
            from models import Product
            product = Product(name="Magic Ring", price_cents=1200, stock=2)
            print(product.name)
            print(product.id)
        """)
        product = Product(name="Magic Ring", price_cents=1200, stock=2)
        print("RESULT:", product.name, "| id before saving:", product.id)
        question("Does constructing a Product object by itself insert a database row? yes/no",
                 {"no", "n"}, "No. Constructing the object only creates it in Python.")
        code("""
            # SQL equivalent: SELECT * FROM products WHERE id = 2
            product = session.get(Product, 2)
            print(product.name)
            print(product.price_cents)
        """)
        product = session.get(Product, 2)
        print("RESULT:", product.name, product.price_cents)
        print("If id does not exist, session.get() returns None.")
    task(3, "orm_exercises.py", """
        Complete build_product and get_product in orm_exercises.py.
        Return a Product, not a tuple, dictionary or string.
        A newly constructed product has not been saved yet.

        Also open model_exercise.py and finish defining Customer.
        Add the name and email mapped columns, using Product.name as a guide.
        Base.metadata.create_all(engine) creates the tables described by models.
    """)


def level4():
    from sqlalchemy import select
    from database import make_orm_session
    from models import Product
    heading(4, "Query with the ORM", "Turn SELECT and WHERE into Python expressions.")
    with make_orm_session() as session:
        code("""
            from sqlalchemy import select
            from models import Product
            statement = select(Product).order_by(Product.id)
            products = session.scalars(statement).all()
            for product in products:
                print(product.name, product.stock)
        """)
        statement = select(Product).order_by(Product.id)
        print("\nSQL generated by SQLAlchemy:")
        print(statement)
        print_rows([(p.name, p.stock) for p in session.scalars(statement).all()])
        print("select() builds a statement. scalars() executes it and yields objects; all() collects them.")
        code("""
            statement = (
                select(Product)
                .where(Product.price_cents <= 1000)
                .order_by(Product.id)
            )
            products = session.scalars(statement).all()
        """)
        statement = select(Product).where(Product.price_cents <= 1000).order_by(Product.id)
        print_rows([(p.name, p.price_cents) for p in session.scalars(statement).all()])
        question("For in-stock products, should the filter be Product.stock > 0 or Product.stock == 0?",
                 {"> 0", ">0", "product.stock > 0", "product.stock>0", "first"},
                 "Product.stock > 0. The ORM translates the Python expression into a SQL condition.")
    task(4, "orm_exercises.py", """
        Complete list_products, affordable_products and in_stock_products.
        Use select(Product).where(...).order_by(Product.id).
        Use the column attribute Product.stock, not an individual product's stock.
    """)


def level5():
    from sqlalchemy import select
    from database import make_orm_session
    from models import Product
    heading(5, "CRUD with the ORM", "Save, modify and delete Python objects.")
    with make_orm_session() as session:
        code("""
            product = Product(name="Magic Ring", price_cents=1200, stock=2)
            session.add(product)
            session.commit()
            new_id = product.id
            print(new_id)
        """)
        product = Product(name="Magic Ring", price_cents=1200, stock=2)
        session.add(product)
        session.commit()
        new_id = product.id
        print("RESULT: saved", product)
        code("""
            product = session.get(Product, new_id)
            product.stock = 7
            session.commit()
            print(product.stock)
        """)
        product = session.get(Product, new_id)
        product.stock = 7
        session.commit()
        print("RESULT: stock is now", product.stock)
        print("SQLAlchemy tracks changes on database-loaded objects. commit() saves them.")
        question("Which method makes your database changes permanent: add() or commit()?",
                 {"commit", "commit()", "session.commit()"}, "commit(). add() tells the session about a new object.")
        code("""
            product = session.get(Product, new_id)
            session.delete(product)
            session.commit()
            print(session.get(Product, new_id))
        """)
        session.delete(product)
        session.commit()
        print("RESULT:", session.get(Product, new_id))
        print("SQLAlchemy still uses INSERT, UPDATE and DELETE behind the scenes.")
        print("For a missing id, check for None before editing or deleting.")
    task(5, "orm_exercises.py", """
        Complete create_product, set_stock and remove_product.
        Use session.add(), assignment to a mapped attribute, and session.delete().
        Each write needs session.commit(). Return False if an id is missing.
    """)


def level6():
    from database import make_orm_session
    from models import Product, Category
    from sqlalchemy import select
    heading(6, "Relationships", "Link tables with foreign keys using Python objects.")
    print("""
CATEGORIES                     PRODUCTS
id | name                       id | name           | category_id
1  | Consumables    <---------- 1  | Health Potion  | 1
                    <---------- 3  | Mana Potion    | 1
2  | Equipment      <---------- 2  | Iron Sword     | 2
                    <---------- 4  | Wooden Shield  | 2
                                5  | Torch          | NULL

One category can have MANY products; each product has zero or one category.
A foreign key (products.category_id) references categories.id.
A relationship lets you navigate between related Python objects.
""")
    with make_orm_session() as session:
        code("""
            product = session.get(Product, 1)
            print(product.category.name)
            category = session.get(Category, 1)
            for item in category.products:
                print(item.name)
        """)
        product = session.get(Product, 1)
        category = session.get(Category, 1)
        print("RESULT:", product.category.name)
        print_rows([item.name for item in category.products])
        code("""
            product = session.get(Product, 5)
            category = session.get(Category, 2)
            product.category = category
            session.commit()
            print(product.category_id)
        """)
        product = session.get(Product, 5)
        product.category = session.get(Category, 2)
        session.commit()
        print("RESULT:", product.category_id)
        question("What is the foreign key on Product: id or category_id?",
                 {"category_id", "product.category_id"}, "category_id. It references the category's primary key.")
        code("""
            # The ORM equivalent of a JOIN:
            statement = (
                select(Product)
                .join(Product.category)
                .where(Category.name == "Equipment")
                .order_by(Product.id)
            )
            print([p.name for p in session.scalars(statement).all()])
        """)
        statement = (select(Product).join(Product.category)
                     .where(Category.name == "Equipment").order_by(Product.id))
        print("RESULT:", [p.name for p in session.scalars(statement).all()])
    task(6, "orm_exercises.py", """
        Complete create_category, assign_category and products_in_category.
        Test a missing product/category before changing anything.
        Try relationship navigation and filtering by Product.category_id.
    """)


def level7():
    from database import make_orm_session
    from models import Product
    heading(7, "Build a real app", "Combine CRUD, validation and persistence.")
    print("""
The shop needs a sale operation. A good database program must reject invalid
operations before saving. Example: we have 3 Iron Swords. A sale of 5 is
invalid, even though setting the stock to -2 would technically be possible.

Algorithm:
1. Find the product.
2. Validate the quantity and current stock.
3. Subtract quantity from stock.
4. Commit the change.
5. Return True, or False if validation failed.
""")
    with make_orm_session() as session:
        code("""
            product = session.get(Product, 2)
            quantity = 1
            if product is not None and 0 < quantity <= product.stock:
                product.stock -= quantity
                session.commit()
                print("Sale successful!")
            else:
                print("Invalid sale.")
        """)
        product = session.get(Product, 2)
        quantity = 1
        if product is not None and 0 < quantity <= product.stock:
            product.stock -= quantity
            session.commit()
            print("RESULT: Sale successful! Remaining stock:", product.stock)
        question("If stock is 2 and the customer asks for 4, should we commit the sale? yes/no",
                 {"no", "n"}, "No. Keep the database unchanged and return False.")
    print("The final terminal application creates a real shop.db file next to the module.")
    print("Unlike the temporary lesson databases, its inventory persists between runs.")
    task(7, "orm_exercises.py", """
        Complete sell_product and run the checker.
        Then run python check.py all, followed by python shop_app.py.
        Add a product, restock it, assign a category, sell it, and restart the app.
        Bonus: add a menu option to find all products with stock below 5.
    """)


LESSONS = [
    ("Python talks to SQLite", level1),
    ("CRUD with SQL", level2),
    ("Meet the ORM", level3),
    ("Query with the ORM", level4),
    ("CRUD with the ORM", level5),
    ("Relationships", level6),
    ("Build a real app", level7),
]


def run_level(number):
    try:
        LESSONS[number - 1][1]()
    except ModuleNotFoundError as exc:
        if exc.name == "sqlalchemy":
            print("\nSQLAlchemy is needed for Levels 3-7.")
            print("Install it: python -m pip install -r requirements.txt")
            return False
        raise
    return True


def main():
    global INTERACTIVE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("level", nargs="?", type=int, choices=range(1, 8))
    parser.add_argument("--all", action="store_true", help="Review all levels without pauses")
    args = parser.parse_args()
    if args.all:
        INTERACTIVE = False
        for number in range(1, 8):
            if not run_level(number):
                return 1
    elif args.level:
        return 0 if run_level(args.level) else 1
    else:
        while True:
            print("\n=== ALEX'S GAME SHOP | SQLITE + SQLALCHEMY ===")
            for number, (title, _) in enumerate(LESSONS, 1):
                print(f"{number}. {title}")
            print("0. Exit")
            choice = input("Choose a lesson: ").strip()
            if choice in {"0", "q", "quit"}:
                break
            if choice in {str(i) for i in range(1, 8)}:
                run_level(int(choice))
            else:
                print("Choose a number from 0 to 7.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nSee you next time!")
