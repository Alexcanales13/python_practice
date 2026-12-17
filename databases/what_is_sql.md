# What is SQL?

A shield costs 120 gold. **Which heroes can afford one?**

You could read every character's gold balance and write down the names. That works for six heroes. What if the game has 60,000 heroes and their balances change after every quest?

**SQL** stands for **Structured Query Language**. It's a language for asking questions about data and making changes to it. You can write the rule for buying a shield once, then run it again whenever you want an up-to-date answer.

## Where does the data live?

A **database** is an organized collection of data. In a relational database, we organize data into tables that can be connected to one another. Here's the starting `characters` table in Lost Kingdom.

| id | name | role | level | gold |
|---:|---|---|---:|---:|
| 1 | Arthur | Knight | 10 | 250 |
| 2 | Merlin | Mage | 15 | 500 |
| 3 | Robin | Archer | 8 | 120 |
| 4 | Luna | Mage | 6 | 250 |
| 5 | Kai | Knight | 12 | 80 |
| 6 | Iris | Archer | 3 | 0 |

- A **row** represents one character. Robin's row contains five values.
- A **column** describes one property across all characters. Read down the gold column to see everyone's balance.
- A **data type** describes the kind of value a column holds. We use `TEXT` for names and `INTEGER` for whole numbers like gold.
- A **primary key** uniquely identifies a row. If another player names their character Robin, we can still find the original Robin by looking for id 3.

**Pause and predict.** Which names would you put on the shield list? Decide whether Robin belongs before reading on.

## Read your first query

A **query** is a question written in a form the database can run.

```sql
SELECT name, gold
FROM characters
WHERE gold >= 120
ORDER BY gold DESC, name ASC;
```

Read the query aloud. “Show me names and gold balances from the characters table. Keep anyone with at least 120 gold. Put the richest first, and sort ties alphabetically.”

| Part | What it does |
|---|---|
| `SELECT name, gold` | Chooses the columns to show |
| `FROM characters` | Names the table to read |
| `WHERE gold >= 120` | Keeps rows that meet the condition |
| `ORDER BY gold DESC, name ASC` | Sorts by decreasing gold, then increasing name |
| `;` | Tells our practice console the statement is complete |

Here is the **result**, the rows the query returns.

| name | gold |
|---|---:|
| Merlin | 500 |
| Arthur | 250 |
| Luna | 250 |
| Robin | 120 |

Robin qualifies because `>=` includes equality. Arthur comes before Luna because they have the same balance. Kai and Iris are still in the database. Running this SELECT leaves all six rows unchanged.

## How does this relate to Python?

Imagine you already have the roster in a Python list of dictionaries called `heroes`. To find the heroes who can buy a shield, you might write this loop.

```python
for hero in heroes:
    if hero["gold"] >= 120:
        print(hero["name"])
```

Here's the same filter in SQL.

```sql
SELECT name FROM characters WHERE gold >= 120;
```

In Python you wrote the loop. In SQL you describe which rows you want, and the database engine figures out how to find them. Without ORDER BY, the order of the results isn't guaranteed.

## SQL, SQLite and Python

| Name | Job in this project |
|---|---|
| SQL | The language you type to ask questions and change data |
| SQLite | The database engine that runs your SQL and manages the data |
| Python | Runs the practice console and displays the results |
| `practice.db` | The file where SQLite saves your changes between sessions |

## What else can SQL do?

The four everyday operations are called **CRUD**. Creating a new record means adding a row. Creating the table itself is a separate step called `CREATE TABLE`.

| Operation | SQL command | Example from the game |
|---|---|---|
| Create | `INSERT` | Register a new hero |
| Read | `SELECT` | Find heroes who can afford a shield |
| Update | `UPDATE` | Award Robin 30 gold |
| Delete | `DELETE` | Remove a retired character |

Before changing data, preview the rows with the same WHERE condition. For example, who would receive this quest reward?

```sql
SELECT id, name, gold FROM characters WHERE id = 3;
```

On the starting roster, you should see only Robin with 120 gold. If you want to give Robin the reward, run this statement once.

```sql
UPDATE characters SET gold = gold + 30 WHERE id = 3;
```

Run the previous SELECT again. Robin should have 150 gold. **Leaving off WHERE would give every hero the reward.** Each time you run this UPDATE, Robin gets another 30 gold.

## Why have more than one table?

A hero can carry several items. Many heroes can carry the same kind of item. We keep the details in three tables.

| Table | What one row tells us |
|---|---|
| `characters` | Hero 1 is Arthur. |
| `items` | Item 1 is a Potion worth 20 gold. |
| `inventory` | Hero 1 carries two of item 1. |

In inventory, `character_id` and `item_id` are **foreign keys**. Each points to a row in another table. A SQL operation called JOIN lets us follow those connections to show “Arthur owns two Potions.” If the shop changes the Potion price, we only need to edit one row in items.

## Try it yourself

From the databases folder, run `python play.py` in PowerShell. If you tried the reward example, type `.reset` and confirm with `y` to restore the starting data. This replaces your practice changes.

1. Change the shield query from `>=` to `>`. Who disappears?
2. Show just the names of the Mages. Hint — use `WHERE role = 'Mage'`. SQL uses one equals sign for comparison and single quotes for text.
3. Find everyone with fewer than 100 gold. Which of them has the highest level?

### Check your thinking

1. Robin disappears because 120 is equal to the price.
2. Merlin and Luna are the two Mages.
3. Kai and Iris have fewer than 100 gold. Kai has the higher level at 12.

When you're ready, type `.quit` to return to PowerShell. Open README.md for the guided mission.
