import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent


# --------------------------------------------------
# DATABASE SETUP
# --------------------------------------------------

def fresh():
    connection = sqlite3.connect(":memory:")

    sql_file = ROOT / "kingdom.sql"

    connection.executescript(
        sql_file.read_text(encoding="utf-8")
    )

    return connection


# --------------------------------------------------
# DISPLAY HELPERS
# --------------------------------------------------

def divider():
    print("\n" + "=" * 65)


def pause():
    input("\nPress ENTER to continue...")


def display_results(cursor):

    if cursor.description is None:
        print(f"\nRows affected: {cursor.rowcount}")
        return

    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()

    widths = []

    for index, column in enumerate(columns):

        width = len(column)

        for row in rows:
            width = max(width, len(str(row[index])))

        widths.append(width + 3)

    print()

    for index, column in enumerate(columns):
        print(column.ljust(widths[index]), end="")

    print()
    print("-" * sum(widths))

    for row in rows:

        for index, value in enumerate(row):
            print(str(value).ljust(widths[index]), end="")

        print()

    print(f"\n{len(rows)} row(s) returned.")


def show_tables(connection):

    for table in ["characters", "items", "inventory"]:

        divider()
        print(f"TABLE: {table.upper()}")

        cursor = connection.execute(
            f"SELECT * FROM {table}"
        )

        display_results(cursor)


# --------------------------------------------------
# SQL EXAMPLES
# --------------------------------------------------

def demonstrate(connection, query, table=None):

    print("\nEXAMPLE:\n")
    print(query)

    input("\nPress ENTER to execute this SQL...")

    cursor = connection.execute(query)

    print("\nRESULT:")

    display_results(cursor)

    if table:

        print(f"\nUpdated {table} table:")

        cursor = connection.execute(
            f"SELECT * FROM {table}"
        )

        display_results(cursor)


# --------------------------------------------------
# STUDENT PRACTICE
# --------------------------------------------------

def database_state(connection):

    return {
        table: connection.execute(
            f"SELECT * FROM {table} ORDER BY 1, 2"
        ).fetchall()

        for table in ["characters", "items", "inventory"]
    }


def practice(question, answer, hint, ordered=False):

    divider()

    print("YOUR TURN!")
    print()
    print(question)

    print("\nAvailable commands:")
    print("  hint    - Get a hint")
    print("  answer  - Reveal the solution")
    print("  tables  - Display the database tables")
    print("  skip    - Skip this exercise")
    print("  quit    - Exit the lesson")

    print("\nEnter your SQL and finish with a semicolon.")

    attempts = 0

    while True:

        connection = fresh()
        expected_connection = fresh()

        try:

            query = input("\nSQL> ").strip()

            if not query:
                continue

            command = query.lower()

            if command == "hint":
                print(f"\nHINT: {hint}")
                continue

            if command == "answer":
                print("\nSOLUTION:")
                print(answer)
                continue

            if command == "tables":
                show_tables(connection)
                continue

            if command == "skip":
                print("\nExercise skipped.")
                return False

            if command == "quit":
                print("\nGreat work today!")
                raise SystemExit

            # Allow SQL statements across multiple lines.

            while not sqlite3.complete_statement(query):

                next_line = input("...> ")

                if next_line.strip().lower() == "cancel":
                    query = ""
                    break

                query += "\n" + next_line

            if not query:
                continue

            attempts += 1

            expected_cursor = expected_connection.execute(answer)

            student_cursor = connection.execute(query)

            correct = False

            # Check SELECT queries

            if expected_cursor.description is not None:

                if student_cursor.description is None:

                    print("\nThis exercise requires a SELECT query.")
                    continue

                expected_rows = expected_cursor.fetchall()

                student_rows = student_cursor.fetchall()

                print("\nYOUR RESULT:")

                for row in student_rows:
                    print(row)

                if ordered:
                    correct = student_rows == expected_rows
                else:
                    correct = (
                        sorted(student_rows, key=str)
                        == sorted(expected_rows, key=str)
                    )

            # Check INSERT, UPDATE and DELETE queries

            else:

                correct = (
                    database_state(connection)
                    == database_state(expected_connection)
                )

                print(
                    f"\nRows affected: {student_cursor.rowcount}"
                )

            if correct:

                print("\nCORRECT! Excellent work!")
                print(f"Attempts: {attempts}")

                return True

            print("\nNot quite. Try again!")

            if attempts >= 2:
                print(f"\nHINT: {hint}")

        except sqlite3.Error as error:

            print("\nSQL ERROR:")
            print(error)

            print("\nCheck your SQL syntax and try again.")

        finally:

            connection.close()
            expected_connection.close()


# --------------------------------------------------
# LESSON CONTENT
# --------------------------------------------------

lessons = [

    {
        "title": "SELECT and FROM",

        "explanation": """
SQL stands for Structured Query Language.

We use SQL to communicate with databases.

SELECT tells the database what information we want.

FROM tells the database where to find that information.

The asterisk (*) means every column.

For example, if we wanted to retrieve every character
in our game, we could write the following query.
""",

        "example": "SELECT * FROM characters;",

        "question": """
Retrieve every column and every row from the items table.
""",

        "answer": "SELECT * FROM items;",

        "hint": "Use SELECT * FROM followed by the table name."
    },

    {
        "title": "Selecting Specific Columns",

        "explanation": """
Sometimes we don't need every column in a table.

Instead of using an asterisk, we can specify exactly
which columns we want.

Multiple columns are separated by commas.
""",

        "example": """
SELECT name, level
FROM characters;
""",

        "question": """
Retrieve the name and gold of every character.

Display the name first and gold second.
""",

        "answer": """
SELECT name, gold
FROM characters;
""",

        "hint": "Replace the asterisk with name, gold."
    },

    {
        "title": "Filtering Data with WHERE",

        "explanation": """
WHERE allows us to filter records.

Think about an if statement in Python.

Python example:

    if character["role"] == "Knight":
        print(character)

SQL allows us to perform a similar operation.

Remember:

Python uses == for comparison.
SQL uses = for comparison.

Text values in SQL use single quotes.
""",

        "example": """
SELECT *
FROM characters
WHERE role = 'Knight';
""",

        "question": """
Retrieve every column for characters whose role is Mage.
""",

        "answer": """
SELECT *
FROM characters
WHERE role = 'Mage';
""",

        "hint": "Use WHERE role = 'Mage'"
    },

    {
        "title": "Comparison Operators",

        "explanation": """
SQL supports comparison operators.

=     Equal to
!=    Not equal to
>     Greater than
<     Less than
>=    Greater than or equal to
<=    Less than or equal to

We can use these operators to compare numbers.
""",

        "example": """
SELECT name, level
FROM characters
WHERE level >= 10;
""",

        "question": """
Retrieve the name and gold of every character
who has less than 150 gold.
""",

        "answer": """
SELECT name, gold
FROM characters
WHERE gold < 150;
""",

        "hint": "Use the less than operator with gold."
    },

    {
        "title": "AND and OR",

        "explanation": """
Sometimes we need to check multiple conditions.

AND requires both conditions to be true.

OR requires at least one condition to be true.

For example, we might want characters who are
Knights AND have reached level 10.
""",

        "example": """
SELECT *
FROM characters
WHERE role = 'Knight'
AND level >= 10;
""",

        "question": """
Retrieve every column for characters who are
either Mages OR Archers.
""",

        "answer": """
SELECT *
FROM characters
WHERE role = 'Mage'
OR role = 'Archer';
""",

        "hint": "Use OR between two complete conditions."
    },

    {
        "title": "Sorting with ORDER BY",

        "explanation": """
ORDER BY allows us to sort our results.

ASC means ascending order.

Smallest to largest.
A to Z.

DESC means descending order.

Largest to smallest.
Z to A.

Let's sort our characters from the highest level
to the lowest level.
""",

        "example": """
SELECT name, level
FROM characters
ORDER BY level DESC;
""",

        "question": """
Retrieve the name and price of every item.

Sort the results from cheapest to most expensive.
""",

        "answer": """
SELECT name, price
FROM items
ORDER BY price ASC;
""",

        "hint": "Use ORDER BY price ASC.",

        "ordered": True
    },

    {
        "title": "Limiting Results with LIMIT",

        "explanation": """
LIMIT controls how many records are returned.

Imagine our game has one million players.

What if we only want to see the three
highest-level players?

We can combine ORDER BY with LIMIT.
""",

        "example": """
SELECT name, level
FROM characters
ORDER BY level DESC
LIMIT 3;
""",

        "question": """
Retrieve the name and price of the two most
expensive items.

Display the most expensive item first.
""",

        "answer": """
SELECT name, price
FROM items
ORDER BY price DESC
LIMIT 2;
""",

        "hint": "Use ORDER BY price DESC followed by LIMIT 2.",

        "ordered": True
    },

    {
        "title": "Adding Data with INSERT INTO",

        "explanation": """
So far we have only retrieved information.

Now we are going to add information.

INSERT INTO creates a new record.

First, specify the table and columns.

Then use VALUES to supply the information.

SQLite automatically generates our character ID.
""",

        "example": """
INSERT INTO characters (name, role, level, gold)
VALUES ('Nova', 'Knight', 1, 50);
""",

        "table": "characters",

        "question": """
Create a new character with the following information:

Name: Alex
Role: Mage
Level: 1
Gold: 100
""",

        "answer": """
INSERT INTO characters (name, role, level, gold)
VALUES ('Alex', 'Mage', 1, 100);
""",

        "hint": "Use INSERT INTO characters followed by VALUES."
    },

    {
        "title": "Changing Data with UPDATE",

        "explanation": """
UPDATE allows us to modify existing records.

SET specifies which values we want to change.

WHERE specifies which records we want to modify.

IMPORTANT:

Forgetting WHERE can update every row in the table.

Always check which records you are targeting first.
""",

        "example": """
UPDATE characters
SET gold = gold + 50
WHERE id = 1;
""",

        "table": "characters",

        "question": """
Robin has completed a quest!

Give Robin an additional 100 gold.

Robin's character ID is 3.
""",

        "answer": """
UPDATE characters
SET gold = gold + 100
WHERE id = 3;
""",

        "hint": "Use SET gold = gold + 100."
    },

    {
        "title": "Removing Data with DELETE",

        "explanation": """
DELETE removes records from a table.

We use WHERE to determine which records to remove.

IMPORTANT:

A DELETE statement without WHERE can remove
every record from a table.

Always preview the records with SELECT first.

Our database also removes a character's inventory
when that character is deleted.
""",

        "example": """
DELETE FROM characters
WHERE id = 6;
""",

        "table": "characters",

        "question": """
Remove the character named Kai from the database.

Kai's character ID is 5.
""",

        "answer": """
DELETE FROM characters
WHERE id = 5;
""",

        "hint": "Use DELETE FROM characters with a WHERE condition."
    },

    {
        "title": "Aggregate Functions",

        "explanation": """
Aggregate functions perform calculations
across multiple records.

COUNT(*) counts records.

SUM() adds values together.

AVG() calculates an average.

MAX() finds the largest value.

MIN() finds the smallest value.

Let's calculate some statistics about our characters.
""",

        "example": """
SELECT
    COUNT(*) AS total_characters,
    SUM(gold) AS total_gold,
    AVG(level) AS average_level
FROM characters;
""",

        "question": """
Calculate the total price of all items in the shop.

Return only the total.
""",

        "answer": """
SELECT SUM(price)
FROM items;
""",

        "hint": "Use SUM() with the price column."
    },

    {
        "title": "Introduction to JOIN",

        "explanation": """
Our database contains three tables.

characters
items
inventory

The inventory table stores IDs instead of names.

A JOIN allows us to combine related information
from multiple tables.

ON specifies how the records are connected.

For example:

characters.id connects to inventory.character_id

items.id connects to inventory.item_id

Let's retrieve character names alongside
their inventory quantities.
""",

        "example": """
SELECT
    characters.name,
    inventory.quantity
FROM inventory
JOIN characters
ON inventory.character_id = characters.id;
""",

        "question": """
Retrieve the item name and quantity for every
record in the inventory table.

Combine the items table with the inventory table.
""",

        "answer": """
SELECT
    items.name,
    inventory.quantity
FROM inventory
JOIN items
ON inventory.item_id = items.id;
""",

        "hint": "JOIN items ON inventory.item_id = items.id"
    }
]


# --------------------------------------------------
# MAIN LESSON
# --------------------------------------------------

def main():

    divider()

    print("             LOST KINGDOM")
    print("       INTRODUCTION TO DATABASES")
    print("         Interactive SQL Course")

    divider()

    print("""
Welcome, Alex!

Today you will learn how to communicate with a database.

You will learn how to:

    - Retrieve information
    - Filter information
    - Sort information
    - Add new records
    - Update existing records
    - Delete records
    - Perform calculations
    - Connect multiple tables

Each lesson contains an explanation, an example,
and an exercise for you to complete.

Every exercise starts with the original database.

Don't worry about making mistakes!
Your changes are temporary.
""")

    pause()

    connection = fresh()

    print("\nLet's explore our database!")

    show_tables(connection)

    connection.close()

    pause()

    divider()

    print("AVAILABLE LESSONS\n")

    for number, lesson in enumerate(lessons, start=1):
        print(f"{number}. {lesson['title']}")

    while True:

        start = input(
            "\nEnter a lesson number or press ENTER to start from 1: "
        ).strip()

        if not start:
            start = 1
            break

        if start.isdigit() and 1 <= int(start) <= len(lessons):
            start = int(start)
            break

        print("Please enter a valid lesson number.")

    score = 0
    completed = 0

    for number in range(start - 1, len(lessons)):

        lesson = lessons[number]

        divider()

        print(f"LESSON {number + 1}: {lesson['title']}")

        divider()

        print(lesson["explanation"])

        connection = fresh()

        demonstrate(
            connection,
            lesson["example"],
            lesson.get("table")
        )

        connection.close()

        pause()

        correct = practice(
            lesson["question"],
            lesson["answer"],
            lesson["hint"],
            lesson.get("ordered", False)
        )

        completed += 1

        if correct:
            score += 1

        divider()

        print(f"Current score: {score}/{completed}")

        choice = input(
            "\nPress ENTER for the next lesson or type quit: "
        ).strip().lower()

        if choice == "quit":
            break

    divider()

    print("SESSION COMPLETE!")

    print(f"\nLessons attempted: {completed}")
    print(f"Exercises completed correctly: {score}")

    if completed > 0:
        percentage = (score / completed) * 100
        print(f"Score: {percentage:.1f}%")

    print("\nNext steps:")
    print("1. Complete practice.sql")
    print("2. Run python check.py")
    print("3. Complete your homework")

    divider()


if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nLesson ended. See you next time!")