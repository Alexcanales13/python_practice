# Lost Kingdom | The guild database

The guild needs two heroes for a mission. Who has reached level 10? Who can buy a shield? Can you pay one hero without paying the whole guild?

**Goal** — Read a roster, answer questions with SQL and safely change individual records. You only need Python 3 with SQLite support. No server, extensions or package installation required.

## Start here

Open the databases folder in VS Code. Open a terminal in that folder and run the following.

```powershell
python play.py
```

If Windows cannot find Python, try `py` in place of `python`. At the SQL prompt, type one statement at a time. End each with a semicolon.

```sql
SELECT * FROM characters;
```

You should see six heroes. Try a change, quit and reopen the console. Changes persist in practice.db. The original kingdom.db is a ready-made copy for a SQLite viewer. The console and checker build their own copies from kingdom.sql.

| Console command | Effect |
| --- | --- |
| .tables | Show the tables and their column definitions |
| .clear | Cancel an unfinished statement |
| .reset | Confirm with y to restore the practice data. Your worksheet files are untouched. |
| .quit | Return to PowerShell |

## 1 · Read the roster

Think of a Python list of dictionaries. Each dictionary represents one hero. In a **table**, each horizontal **row** represents one hero and each **column** describes one property. A **database** stores related tables together. SQL is the language you use to ask questions and change data.

| id | name | role | level | gold |
| --- | --- | --- | --- | --- |
| 1 | Arthur | Knight | 10 | 250 |
| 2 | Merlin | Mage | 15 | 500 |
| 3 | Robin | Archer | 8 | 120 |
| 4 | Luna | Mage | 6 | 250 |
| 5 | Kai | Knight | 12 | 80 |
| 6 | Iris | Archer | 3 | 0 |

Names and roles use TEXT. Levels and gold use INTEGER for whole numbers. The **primary key** is the unique id for each row. Two players may choose the same name. Their ids still identify them separately.

Open kingdom.sql and find CREATE TABLE characters. NOT NULL requires a value. CHECK prevents negative gold. Which rule would reject a level of zero?

## 2 · Recruit a team

Predict the names before running this query.

```sql
SELECT name, gold
FROM characters
WHERE level >= 8 AND gold >= 100
ORDER BY gold DESC
LIMIT 2;
```

Read FROM first to find the table. WHERE keeps matching rows. AND requires both tests to pass. SELECT chooses columns. ORDER BY sorts them, with DESC putting the largest first. LIMIT keeps the first two results.

You should get Merlin (500) and Arthur (250). Remove LIMIT and try again. Why does Robin appear? Why is Kai still missing?

For text use single quotes, as in `WHERE role = 'Knight'`. SQL compares with one equals sign. Use ASC for ascending order. To break ties use a second column, for example `ORDER BY level DESC, id ASC`.

**Your turn** — Open practice.sql. Write answers under Q1–Q4 and save. Keep the numbered comments. Type .quit in the console, then run `python check.py` from PowerShell. Unfinished questions can wait. Each check uses the starting data, independent of the console.

## 3 · Create, read, update and delete (CRUD)

Restart the console. Run each statement separately. First register a new hero. SQLite supplies a unique integer id when you leave it out.

```sql
INSERT INTO characters (name, role, level, gold)
VALUES ('Nova', 'Scout', 2, 40);

SELECT * FROM characters WHERE name = 'Nova';
```

On a fresh save Nova has id 7. Check the actual id before proceeding. Substitute it below if needed.

```sql
SELECT name, gold FROM characters WHERE id = 7;

UPDATE characters SET gold = gold + 10 WHERE id = 7;

SELECT name, gold FROM characters WHERE id = 7;
```

Nova should now have 50 gold. A missing WHERE on UPDATE or DELETE affects every row. **Preview the same WHERE with SELECT first**, check the row count, then make the change. Deleting a hero in this database also deletes that hero's inventory through ON DELETE CASCADE.

```sql
SELECT * FROM characters WHERE id = 7;

DELETE FROM characters WHERE id = 7;

SELECT * FROM characters WHERE id = 7;
```

An empty result means the hero is gone. Finish Q5–Q7 in practice.sql and check again. Then open homework/README.md.

## 4 · Optional next lesson — Who owns what?

items lists the shop stock. inventory connects a hero to an item and records how many they own. A **foreign key** points to a row in another table. The pair (character_id, item_id) identifies one stack. One hero can own many items, and many heroes can own the same kind of item.

```sql
SELECT characters.name, inventory.quantity
FROM inventory
JOIN characters ON inventory.character_id = characters.id
WHERE inventory.item_id = 1
ORDER BY characters.name;
```

Arthur owns two Potions and Luna owns three. JOIN matches the ids so you can display names. For the last homework question, try joining inventory to items instead.

To summarize groups, try the following.

```sql
SELECT role, COUNT(*) FROM characters GROUP BY role ORDER BY role;
```

COUNT(*) counts rows. SUM(gold) adds the gold values in each group.
