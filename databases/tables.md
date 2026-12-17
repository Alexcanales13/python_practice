# Lost Kingdom — Database Reference

Use this reference while completing your SQL practice problems and homework.

Our database contains three tables:

- `characters` — Stores information about each character.
- `items` — Stores information about available items.
- `inventory` — Stores which characters own which items.

---

# 1. Characters Table

The `characters` table stores information about every character in the game.

## Table Structure

| Column | Data Type | Description |
|--------|-----------|-------------|
| id | INTEGER | Unique character identifier (Primary Key) |
| name | TEXT | Character's name |
| role | TEXT | Character's class |
| level | INTEGER | Character's current level |
| gold | INTEGER | Amount of gold the character owns |

## Starting Data

| id | name | role | level | gold |
|----|--------|--------|-------|------|
| 1 | Arthur | Knight | 10 | 250 |
| 2 | Merlin | Mage | 15 | 500 |
| 3 | Robin | Archer | 8 | 120 |
| 4 | Luna | Mage | 6 | 250 |
| 5 | Kai | Knight | 12 | 80 |
| 6 | Iris | Archer | 3 | 0 |

## View the entire table

```sql
SELECT * FROM characters;
```

## View specific columns

```sql
SELECT name, level
FROM characters;
```

## Questions to think about

- Who has the most gold?
- Who has the highest level?
- How many Knights are there?
- Which characters have less than 100 gold?
- Can two characters have the same name?
- Can two characters have the same ID?

---

# 2. Items Table

The `items` table stores information about items available in the shop.

## Table Structure

| Column | Data Type | Description |
|--------|-----------|-------------|
| id | INTEGER | Unique item identifier (Primary Key) |
| name | TEXT | Name of the item |
| price | INTEGER | Cost of the item in gold |

## Starting Data

| id | name | price |
|----|--------|-------|
| 1 | Potion | 20 |
| 2 | Shield | 120 |
| 3 | Bow | 90 |
| 4 | Staff | 300 |
| 5 | Map | 50 |

## View the entire table

```sql
SELECT * FROM items;
```

## View items ordered by price

```sql
SELECT name, price
FROM items
ORDER BY price ASC;
```

## Questions to think about

- What is the most expensive item?
- What is the cheapest item?
- Which items cost less than 100 gold?
- Can Arthur afford a Staff?
- How many Potions can Robin afford?

---

# 3. Inventory Table

The `inventory` table keeps track of which characters own which items.

Instead of repeating character names and item names, we reference their IDs.

## Table Structure

| Column | Data Type | Description |
|--------|-----------|-------------|
| character_id | INTEGER | References the characters table |
| item_id | INTEGER | References the items table |
| quantity | INTEGER | Number of items owned |

## Starting Data

| character_id | item_id | quantity |
|--------------|---------|----------|
| 1 | 1 | 2 |
| 1 | 2 | 1 |
| 2 | 4 | 1 |
| 3 | 3 | 1 |
| 4 | 1 | 3 |
| 5 | 5 | 1 |

## View the entire table

```sql
SELECT * FROM inventory;
```

## How do we read this table?

Let's look at the first row.

| character_id | item_id | quantity |
|--------------|---------|----------|
| 1 | 1 | 2 |

Step 1 — Look up character ID 1 in the characters table.

Arthur has an ID of 1.

Step 2 — Look up item ID 1 in the items table.

Potion has an ID of 1.

Step 3 — Look at the quantity.

The quantity is 2.

**Arthur owns 2 Potions!**

## Human-readable inventory

| Character | Item | Quantity |
|-----------|--------|----------|
| Arthur | Potion | 2 |
| Arthur | Shield | 1 |
| Merlin | Staff | 1 |
| Robin | Bow | 1 |
| Luna | Potion | 3 |
| Kai | Map | 1 |

## Questions to think about

- Who owns a Staff?
- Who owns the most Potions?
- Which character owns multiple types of items?
- Which character has no items?
- How many Potions exist across all inventories?

---

# 4. Understanding Relationships

A relational database allows tables to connect to one another.

## Primary Key

A primary key uniquely identifies a record in a table.

Examples:

- `characters.id`
- `items.id`

Every character has a unique ID.
Every item has a unique ID.

## Foreign Key

A foreign key references a record in another table.

| Foreign Key | References |
|-------------|------------|
| inventory.character_id | characters.id |
| inventory.item_id | items.id |

## Composite Primary Key

Sometimes we use multiple columns together to uniquely identify a record.

Our inventory table uses:

```sql
PRIMARY KEY (character_id, item_id)
```

This prevents the same character from having duplicate inventory
rows for the same item.

If Arthur collects another Potion, we increase his quantity.

---

# 5. Database Relationships Diagram

```mermaid
erDiagram
    CHARACTERS ||--o{ INVENTORY : owns
    ITEMS ||--o{ INVENTORY : contains

    CHARACTERS {
        INTEGER id PK
        TEXT name
        TEXT role
        INTEGER level
        INTEGER gold
    }

    ITEMS {
        INTEGER id PK
        TEXT name
        INTEGER price
    }

    INVENTORY {
        INTEGER character_id PK, FK
        INTEGER item_id PK, FK
        INTEGER quantity
    }
```

One character can own many different items.

One type of item can belong to many different characters.

This is called a **many-to-many relationship**.

The inventory table connects the two tables.

---

# 6. Combining Tables with JOIN (Bonus)

What if we want SQL to display character names and item names
instead of their IDs?

We can use a JOIN.

```sql
SELECT
    characters.name AS character_name,
    items.name AS item_name,
    inventory.quantity
FROM inventory
JOIN characters
    ON inventory.character_id = characters.id
JOIN items
    ON inventory.item_id = items.id
ORDER BY characters.id, items.id;
```

## Expected Output

| character_name | item_name | quantity |
|----------------|-----------|----------|
| Arthur | Potion | 2 |
| Arthur | Shield | 1 |
| Merlin | Staff | 1 |
| Robin | Bow | 1 |
| Luna | Potion | 3 |
| Kai | Map | 1 |

We will explore JOIN operations in more detail in a future lesson.

---

# 7. SQL Quick Reference

| Command | Purpose |
|---------|---------|
| SELECT | Retrieve data |
| FROM | Specify a table |
| WHERE | Filter records |
| AND | Require multiple conditions |
| OR | Allow either condition |
| ORDER BY | Sort results |
| ASC | Sort smallest to largest |
| DESC | Sort largest to smallest |
| LIMIT | Restrict the number of results |
| INSERT INTO | Add a record |
| UPDATE | Modify existing records |
| DELETE FROM | Remove records |
| JOIN | Combine related tables |
| COUNT() | Count records or values |
| SUM() | Add values together |
| AVG() | Calculate an average |
| MAX() | Find the largest value |
| MIN() | Find the smallest value |

## Comparison Operators

| Operator | Meaning |
|----------|---------|
| = | Equal to |
| != | Not equal to |
| > | Greater than |
| < | Less than |
| >= | Greater than or equal to |
| <= | Less than or equal to |

---

# 8. Running Your Database

Open your terminal inside the databases folder.

```powershell
python play.py
```

View each table by running these commands individually.

```sql
SELECT * FROM characters;
```

```sql
SELECT * FROM items;
```

```sql
SELECT * FROM inventory;
```

## Terminal Commands

| Command | Purpose |
|---------|---------|
| .tables | Display table structures |
| .reset | Restore the original database |
| .clear | Cancel an unfinished SQL statement |
| .quit | Exit the database console |

Remember to end every SQL statement with a semicolon.

Your database may change as you complete exercises.
Use `.reset` to restore the original data shown in this reference.