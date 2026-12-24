"""Run a level's tests against your functions, using fresh temporary databases.

Examples:
    python check.py 1
    python check.py 5
    python check.py all
    python check.py all --solutions   # Teacher self-check
"""
import argparse
import unittest
from data import make_sql_db

SQL = None
ORM = None
MODEL = None


class SQLTestCase(unittest.TestCase):
    def setUp(self):
        self.conn = make_sql_db()
        self.addCleanup(self.conn.close)

    def row(self, product_id):
        return self.conn.execute(
            "SELECT id, name, price_cents, stock FROM products WHERE id = ?",
            (product_id,),
        ).fetchone()


class SQLReads(SQLTestCase):
    def test_all_rows(self):
        self.assertEqual(SQL.get_all_products(self.conn), [
            (1, "Health Potion", 500, 10),
            (2, "Iron Sword", 2500, 3),
            (3, "Mana Potion", 750, 0),
            (4, "Wooden Shield", 1500, 4),
            (5, "Torch", 300, 8),
        ])

    def test_find_by_id(self):
        self.assertEqual(SQL.get_product_by_id(self.conn, 2), (2, "Iron Sword", 2500, 3))
        self.assertEqual(SQL.get_product_by_id(self.conn, 5), (5, "Torch", 300, 8))
        self.assertIsNone(SQL.get_product_by_id(self.conn, 999))

    def test_affordable_filter(self):
        self.assertEqual([r[0] for r in SQL.find_affordable_products(self.conn, 750)], [1, 3, 5])
        self.assertEqual(SQL.find_affordable_products(self.conn, 200), [])
        self.assertEqual([r[0] for r in SQL.find_affordable_products(self.conn, 3000)], [1, 2, 3, 4, 5])


class SQLWrites(SQLTestCase):
    def test_insert(self):
        new_id = SQL.add_product(self.conn, "Knight's Helmet", 1900, 6)
        self.assertIsInstance(new_id, int)
        self.assertEqual(self.row(new_id), (new_id, "Knight's Helmet", 1900, 6))
        self.assertFalse(self.conn.in_transaction, "Commit the INSERT.")

    def test_update_existing(self):
        self.assertIs(SQL.update_stock(self.conn, 2, 12), True)
        self.assertEqual(self.row(2), (2, "Iron Sword", 2500, 12))
        self.assertEqual(self.row(1)[3], 10, "Only update the requested row.")
        self.assertFalse(self.conn.in_transaction, "Commit the UPDATE.")

    def test_update_missing(self):
        self.assertIs(SQL.update_stock(self.conn, 999, 1), False)
        self.assertEqual(self.row(1)[3], 10)

    def test_delete(self):
        self.assertIs(SQL.delete_product(self.conn, 3), True)
        self.assertIsNone(self.row(3))
        self.assertIsNotNone(self.row(2), "Only delete the requested row.")
        self.assertFalse(self.conn.in_transaction, "Commit the DELETE.")
        self.assertIs(SQL.delete_product(self.conn, 999), False)


class ORMTestCase(unittest.TestCase):
    def setUp(self):
        from database import make_orm_session
        from models import Category, Product
        self.session = make_orm_session()
        self.Product = Product
        self.Category = Category
        self.addCleanup(self.session.close)

    def product_ids(self, products):
        self.assertIsInstance(products, list)
        for product in products:
            self.assertIsInstance(product, self.Product)
        return [product.id for product in products]


class ORMObjects(ORMTestCase):
    def test_define_customer_model(self):
        from sqlalchemy import create_engine, inspect
        from sqlalchemy.orm import Session
        engine = create_engine("sqlite:///:memory:")
        self.addCleanup(engine.dispose)
        MODEL.Base.metadata.create_all(engine)
        columns = {c["name"]: c for c in inspect(engine).get_columns("customers")}
        for name in ("name", "email"):
            self.assertIn(name, columns, f"Add the mapped {name} column to Customer.")
            self.assertFalse(columns[name]["nullable"])
        with Session(engine) as session:
            customer = MODEL.Customer(name="Alex", email="alex@example.test")
            session.add(customer)
            session.commit()
            customer_id = customer.id
            self.assertEqual(session.get(MODEL.Customer, customer_id).name, "Alex")


    def test_build_object_without_saving(self):
        from sqlalchemy import inspect
        product = ORM.build_product("Crystal Wand", 2600, 4)
        self.assertIsInstance(product, self.Product)
        self.assertEqual((product.name, product.price_cents, product.stock), ("Crystal Wand", 2600, 4))
        self.assertTrue(inspect(product).transient, "Return a new object without saving it.")

    def test_read_by_primary_key(self):
        product = ORM.get_product(self.session, 2)
        self.assertIsInstance(product, self.Product)
        self.assertEqual(product.name, "Iron Sword")
        self.assertEqual(ORM.get_product(self.session, 4).name, "Wooden Shield")
        self.assertIsNone(ORM.get_product(self.session, 999))


class ORMReads(ORMTestCase):
    def test_list_products(self):
        self.assertEqual(self.product_ids(ORM.list_products(self.session)), [1, 2, 3, 4, 5])

    def test_price_filter(self):
        self.assertEqual(self.product_ids(ORM.affordable_products(self.session, 750)), [1, 3, 5])
        self.assertEqual(self.product_ids(ORM.affordable_products(self.session, 200)), [])
        self.assertEqual(self.product_ids(ORM.affordable_products(self.session, 3000)), [1, 2, 3, 4, 5])

    def test_in_stock_filter(self):
        self.assertEqual(self.product_ids(ORM.in_stock_products(self.session)), [1, 2, 4, 5])
        self.session.get(self.Product, 1).stock = 0
        self.session.commit()
        self.assertEqual(self.product_ids(ORM.in_stock_products(self.session)), [2, 4, 5])


class ORMWrites(ORMTestCase):
    def test_create(self):
        new_id = ORM.create_product(self.session, "Silver Dagger", 1300, 2)
        self.assertIsInstance(new_id, int)
        self.session.rollback()  # If the function didn't commit, its write is lost.
        product = self.session.get(self.Product, new_id)
        self.assertIsNotNone(product, "Did you commit the new Product?")
        self.assertEqual((product.name, product.price_cents, product.stock), ("Silver Dagger", 1300, 2))

    def test_set_stock(self):
        self.assertIs(ORM.set_stock(self.session, 4, 15), True)
        self.session.rollback()
        self.assertEqual(self.session.get(self.Product, 4).stock, 15, "Did you commit the update?")
        self.assertEqual(self.session.get(self.Product, 1).stock, 10)
        self.assertIs(ORM.set_stock(self.session, 999, 1), False)

    def test_remove(self):
        self.assertIs(ORM.remove_product(self.session, 5), True)
        self.session.rollback()
        self.assertIsNone(self.session.get(self.Product, 5), "Did you commit the delete?")
        self.assertIsNotNone(self.session.get(self.Product, 4))
        self.assertIs(ORM.remove_product(self.session, 999), False)


class ORMRelationships(ORMTestCase):
    def test_create_category(self):
        category_id = ORM.create_category(self.session, "Rare Items")
        self.assertIsInstance(category_id, int)
        self.session.rollback()
        category = self.session.get(self.Category, category_id)
        self.assertIsNotNone(category)
        self.assertEqual(category.name, "Rare Items")

    def test_assign_category(self):
        self.assertIs(ORM.assign_category(self.session, 5, 2), True)
        self.session.rollback()
        product = self.session.get(self.Product, 5)
        self.assertEqual(product.category_id, 2)
        self.assertEqual(product.category.name, "Equipment")
        self.assertIs(ORM.assign_category(self.session, 999, 1), False)
        self.assertIs(ORM.assign_category(self.session, 5, 999), False)
        self.assertEqual(product.category_id, 2)

    def test_products_in_category(self):
        self.assertEqual(self.product_ids(ORM.products_in_category(self.session, 1)), [1, 3])
        self.assertEqual(self.product_ids(ORM.products_in_category(self.session, 2)), [2, 4])
        self.assertEqual(self.product_ids(ORM.products_in_category(self.session, 999)), [])


class ORMCapstone(ORMTestCase):
    def test_valid_sale(self):
        self.assertIs(ORM.sell_product(self.session, 1, 3), True)
        self.session.rollback()
        self.assertEqual(self.session.get(self.Product, 1).stock, 7)
        self.assertIs(ORM.sell_product(self.session, 1, 7), True)
        self.session.rollback()
        self.assertEqual(self.session.get(self.Product, 1).stock, 0)

    def test_invalid_sale_does_not_change_stock(self):
        for product_id, quantity in [(1, 0), (1, -1), (1, 11), (999, 1), (3, 1)]:
            with self.subTest(product_id=product_id, quantity=quantity):
                self.assertIs(ORM.sell_product(self.session, product_id, quantity), False)
                self.assertEqual(self.session.get(self.Product, 1).stock, 10)
                self.assertEqual(self.session.get(self.Product, 3).stock, 0)


LEVELS = {
    "1": SQLReads,
    "2": SQLWrites,
    "3": ORMObjects,
    "4": ORMReads,
    "5": ORMWrites,
    "6": ORMRelationships,
    "7": ORMCapstone,
}


def main():
    global SQL, ORM, MODEL
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("level", choices=[*LEVELS, "all"])
    parser.add_argument("--solutions", action="store_true", help="Use teacher reference code")
    args = parser.parse_args()
    levels = list(LEVELS) if args.level == "all" else [args.level]
    if any(n in {"1", "2"} for n in levels):
        if args.solutions:
            from teacher import sql_solutions as SQL
        else:
            import sql_exercises as SQL
    if any(int(n) >= 3 for n in levels):
        try:
            if args.solutions:
                from teacher import orm_solutions as ORM
                if "3" in levels:
                    from teacher import model_solution as MODEL
            else:
                import orm_exercises as ORM
                if "3" in levels:
                    import model_exercise as MODEL
        except ModuleNotFoundError as exc:
            if exc.name == "sqlalchemy":
                print("Install SQLAlchemy first: python -m pip install -r requirements.txt")
                return 1
            raise
    suite = unittest.TestSuite()
    loader = unittest.TestLoader()
    for level in levels:
        suite.addTests(loader.loadTestsFromTestCase(LEVELS[level]))
    print(f"Checking {'teacher reference' if args.solutions else 'your exercises'}: Level(s) {', '.join(levels)}", flush=True)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if result.wasSuccessful():
        print(f"PASS! All {result.testsRun} checks passed. Keep going!")
        return 0
    print("\nLook at the failed test names. NotImplementedError means a TODO is unfinished.")
    print("Fix one function at a time and rerun the same level.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
