# Alex's Game Shop — Python, SQLite & SQLAlchemy ORM

## What you will build

You already know Python functions, loops, lists, dictionaries and basic SQL. Now you will use those skills to build a real inventory application backed by a database.

The project starts with plain SQLite: Python sends SQL strings to the database. Then you will learn an object-relational mapper (ORM), so you can read and write database records using Python classes and objects. At the end, your own functions will power a working terminal application.

No web server, database server, cloud account or API key is required.

## 1. Get ready

Prerequisite: Python 3.10 or newer. Levels 1 and 2 use only standard-library SQLite. Levels 3–7 need SQLAlchemy 2.x. Install it once when you are ready.

Open a terminal inside this **Alex_SQLite_ORM** folder.

### Windows PowerShell

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lesson.py
```

If activation is blocked by your PowerShell settings, you can instead run:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe lesson.py
```

Use that same Python executable for the checker and app.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python lesson.py
```

## 2. How to work through the module

1. Run `python lesson.py` and select a level.
2. Read the explanations, study the displayed syntax and predict the results.
3. Open the exercise file indicated at the end of the level.
4. Replace each matching `raise NotImplementedError` with your own solution. Keep the function names and parameters the same.
5. Run the checker for that level, e.g. `python check.py 1`.
6. If a test fails, read its name and error, fix your code and run it again.
7. Move to the next level after all its tests pass.

You can revisit one lesson with `python lesson.py 3`. To review all examples without pauses, use `python lesson.py --all`.

An unfinished exercise is supposed to fail with `NotImplementedError`. That means it's time to write the function, not that the installation is broken.

## 3. Learning path

| Level | Topic | What you will write | Check |
|---:|---|---|---|
| 1 | Python + SQLite | Read rows, look up IDs, filter prices | `python check.py 1` |
| 2 | SQL CRUD | INSERT, UPDATE, DELETE, commit | `python check.py 2` |
| 3 | ORM fundamentals | Create and read objects; define a Customer model | `python check.py 3` |
| 4 | ORM queries | SELECT, WHERE and ORDER BY using Python | `python check.py 4` |
| 5 | ORM CRUD | Add, modify, delete and commit objects | `python check.py 5` |
| 6 | Relationships | Categories, foreign keys, relationship navigation | `python check.py 6` |
| 7 | Capstone | Validate and process a sale in your shop app | `python check.py 7` |

**Suggested pace:** Levels 1–2 in one session, 3–4 in the next, 5–6 in the following session, then Level 7 and the project challenge. There is no rush; use the quick checks and examples as often as needed.

## 4. The database you are working with

### Products (table: products)

| id | name | price_cents | stock | category_id |
|---:|---|---:|---:|---:|
| 1 | Health Potion | 500 | 10 | 1 |
| 2 | Iron Sword | 2500 | 3 | 2 |
| 3 | Mana Potion | 750 | 0 | 1 |
| 4 | Wooden Shield | 1500 | 4 | 2 |
| 5 | Torch | 300 | 8 | NULL |

### Categories (table: categories)

| id | name |
|---:|---|
| 1 | Consumables |
| 2 | Equipment |

An `id` is a primary key. `category_id` is a foreign key that refers to a category's ID. A product can have no category (NULL in SQL, None in Python).

We store prices as integer cents. For example, 2500 means $25.00.

Every lesson and every test starts with its own **temporary in-memory database**, so you can practice without accidentally changing the next exercise's data.

## 5. Keep these syntax examples nearby

### Raw SQLite: read and write records

```python
row = conn.execute(
    "SELECT name FROM products WHERE id = ?",
    (2,)
).fetchone()

conn.execute(
    "UPDATE products SET stock = ? WHERE id = ?",
    (5, 2)
)
conn.commit()
```

Keep the value separate from SQL using a placeholder. Do not build SQL statements by directly inserting user-provided strings.

### SQLAlchemy: read and write objects

```python
from sqlalchemy import select
from models import Product

item = session.get(Product, 2)
print(item.name)

item.stock = 5
session.commit()

statement = select(Product).where(Product.stock > 0)
items = session.scalars(statement).all()
```

### Mental model

| SQL / database | ORM / Python |
|---|---|
| Table | Mapped class |
| Row | Model instance (object) |
| Column | Mapped attribute |
| SELECT | select() / session.get() |
| INSERT | session.add(new_object) |
| UPDATE | Change an object's attribute |
| DELETE | session.delete(object) |
| COMMIT | session.commit() |
| Foreign key | ForeignKey(...) |
| Related records | relationship(...) and joins |

Remember: SQLite is the database. SQLAlchemy is the library that lets you interact with it through models and sessions. The ORM generates SQL underneath.

## 6. Final project: your game shop

After you finish all the levels:

```bash
python check.py all
python shop_app.py
```

The app uses **your own** ORM functions, not the reference solutions. It creates a local persistent `shop.db` the first time it runs. Do the following:

- View the shop's current inventory.
- Add a new product called Dragon Shield.
- Update its stock to 8.
- Create a category called Legendary.
- Assign Dragon Shield to Legendary.
- Filter the inventory to that category.
- Sell 3 Dragon Shields; the stock should now be 5.
- Attempt to sell 10: the app must reject the sale, leaving stock at 5.
- Quit and run the app again. Verify the changes persisted.
- Delete the product when you're done.

To try a separate shop without touching your current one:

```bash
python shop_app.py --db practice_shop.db
```

### Bonus homework (do after everything passes)

1. Add a function that returns products with fewer than 5 items in stock.
2. Add a menu option called **Low stock report** and call that function.
3. Add a case-insensitive product-name search. Hint: `Product.name.ilike(...)`.
4. Challenge: compute the total inventory value in cents (price multiplied by stock for each item).
5. Challenge: design an Order model with its own ID, a product foreign key and a quantity. Think about how a valid sale could save an order and change stock in one transaction.

A real production app would also need database constraints, migrations for schema changes, transaction/error handling, and a safe strategy for concurrent purchases. This module focuses on learning the fundamentals with a single-user terminal application.

## 7. File guide

| File | Purpose |
|---|---|
| lesson.py | Interactive guided lessons with syntax, actual outputs and questions |
| sql_exercises.py | Your Level 1–2 functions |
| model_exercise.py | Define a model in Level 3 |
| orm_exercises.py | Your Level 3–7 functions |
| models.py | Complete Product and Category examples |
| data.py | The prepared SQLite tables and sample rows |
| database.py | Helpers to create ORM engines and sessions |
| check.py | Automated level-by-level feedback |
| shop_app.py | Terminal project that calls your exercise functions |
| requirements.txt | Installs SQLAlchemy |
| teacher/ | Reference solutions for the teacher |

## Teacher notes (Jared)

Start with `python lesson.py`, not the checker. Have Alex explain what each example does before he writes the exercise. Make him predict output and explain differences between a tuple and an object, and between an object constructed in memory and a committed row.

The checker has 21 tests across seven levels. All tests start from clean databases and include missing IDs, filters using different inputs, commit checks, foreign-key assignments, and invalid sales.

To verify the teacher reference and demonstrate the completed app:

```bash
python check.py all --solutions
python shop_app.py --solutions --db teacher_demo.db
```

The `teacher/` files are optional in Alex's copy; you can keep them separately if you want him to work without the answers. The normal lessons, checker and app do not require those solution files.

