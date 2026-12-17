import json
import re
import sqlite3
import sys

from lesson import ROOT, fresh


# --------------------------------------------------
# LOAD EXPECTED ANSWERS
# --------------------------------------------------

expected = json.loads(
    (ROOT / "expected.json").read_text(encoding="utf-8")
)


# --------------------------------------------------
# DISPLAY HELPERS
# --------------------------------------------------

def divider():
    print("\n" + "=" * 60)


# --------------------------------------------------
# READ STUDENT ANSWERS
# --------------------------------------------------

def load_answers(file_path):

    source = file_path.read_text(encoding="utf-8-sig")

    parts = re.split(
        r"(?m)^-- Q(\d+)[ \t]*$",
        source
    )

    answers = dict(zip(parts[1::2], parts[2::2]))

    return answers


# --------------------------------------------------
# CHECK IF A QUESTION WAS ANSWERED
# --------------------------------------------------

def has_answer(sql):

    for line in sql.splitlines():

        line = line.strip()

        if line and not line.startswith("--"):
            return True

    return False


# --------------------------------------------------
# CHECK SELECT QUERIES
# --------------------------------------------------

def check_select(cursor, target):

    if cursor.description is None:

        print("INCORRECT")
        print("This question requires a SELECT query.")

        return False

    result = [list(row) for row in cursor.fetchall()]

    if result == target:

        print("CORRECT!")
        return True

    print("INCORRECT")

    print(f"Expected number of rows: {len(target)}")
    print(f"Your number of rows: {len(result)}")

    print("\nYour results:")

    for row in result:
        print(row)

    print("\nCheck your:")
    print("  - Selected columns")
    print("  - WHERE conditions")
    print("  - Sorting order")
    print("  - LIMIT statement")

    return False


# --------------------------------------------------
# CHECK INSERT, UPDATE AND DELETE
# --------------------------------------------------

def check_modification(connection, target):

    incorrect_tables = []

    for table, expected_rows in target.items():

        cursor = connection.execute(
            f"SELECT * FROM {table} ORDER BY 1, 2"
        )

        actual_rows = [
            list(row) for row in cursor.fetchall()
        ]

        if actual_rows != expected_rows:
            incorrect_tables.append(table)

    if not incorrect_tables:

        print("CORRECT!")
        return True

    print("INCORRECT")

    print("\nCheck the changes made to:")

    for table in incorrect_tables:
        print(f"  - {table}")

    print("\nMake sure you are modifying the correct records.")
    print("Remember to check your WHERE conditions.")

    return False


# --------------------------------------------------
# CHECK INDIVIDUAL QUESTION
# --------------------------------------------------

def check_question(question_number, sql):

    target = expected[str(question_number)]

    # Every question gets a fresh database.
    connection = fresh()

    try:

        before = connection.total_changes

        cursor = connection.execute(sql)

        # SELECT questions

        if isinstance(target, list):

            if connection.total_changes != before:

                print("INCORRECT")
                print("This question should only retrieve data.")

                return False

            return check_select(cursor, target)

        # INSERT, UPDATE and DELETE questions

        else:

            return check_modification(connection, target)

    except sqlite3.Error as error:

        print("SQL ERROR")
        print(f"\n{error}")

        print("\nCheck your SQL syntax.")
        print("Make sure your table and column names are correct.")

        return False

    finally:

        connection.close()


# --------------------------------------------------
# GRADE AN ASSIGNMENT
# --------------------------------------------------

def grade_assignment(group, file_path, question_numbers):

    divider()

    print(f"LOST KINGDOM - {group.upper()}")

    divider()

    if not file_path.exists():

        print(f"File not found: {file_path}")
        return 0, 0, 0

    answers = load_answers(file_path)

    correct = 0
    incorrect = 0
    unanswered = 0

    for number in question_numbers:

        sql = answers.get(str(number), "")

        print(f"\nQuestion {number}")

        print("-" * 30)

        if not has_answer(sql):

            print("NOT ANSWERED")

            unanswered += 1

            continue

        passed = check_question(number, sql)

        if passed:
            correct += 1

        else:
            incorrect += 1

    return correct, incorrect, unanswered


# --------------------------------------------------
# DISPLAY FINAL SCORE
# --------------------------------------------------

def display_score(correct, incorrect, unanswered):

    total = correct + incorrect + unanswered

    divider()

    print("ASSIGNMENT RESULTS")

    divider()

    print(f"\nTotal questions: {total}")
    print(f"Correct:         {correct}")
    print(f"Incorrect:       {incorrect}")
    print(f"Unanswered:      {unanswered}")

    if total == 0:

        print("\nNo questions were graded.")
        return

    percentage = (correct / total) * 100

    print(f"\nScore: {correct}/{total}")
    print(f"Percentage: {percentage:.1f}%")

    print()

    if percentage == 100:

        print("PERFECT SCORE!")
        print("Excellent work, Alex!")

    elif percentage >= 80:

        print("Great job!")
        print("Review the questions you missed.")

    elif percentage >= 60:

        print("Good progress!")
        print("Keep practicing your SQL skills.")

    else:

        print("Keep practicing!")
        print("Review the interactive lessons for additional help.")

    if unanswered > 0:

        print(f"\nYou still have {unanswered} unanswered question(s).")

    divider()


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

def main():

    mode = "practice"

    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()

    valid_modes = ["practice", "homework", "solution"]

    if mode not in valid_modes:

        print("Invalid command.")

        print("\nAvailable commands:")

        print("python check.py")
        print("python check.py practice")
        print("python check.py homework")
        print("python check.py solution")

        sys.exit(1)

    total_correct = 0
    total_incorrect = 0
    total_unanswered = 0

    assignments = []

    # Student practice

    if mode == "practice":

        assignments.append(
            (
                "Practice",
                ROOT / "practice.sql",
                range(1, 8)
            )
        )

    # Student homework

    elif mode == "homework":

        assignments.append(
            (
                "Homework",
                ROOT / "homework" / "homework.sql",
                range(8, 15)
            )
        )

    # Instructor solutions

    elif mode == "solution":

        assignments.append(
            (
                "Practice Solutions",
                ROOT / "solution" / "practice.sql",
                range(1, 8)
            )
        )

        assignments.append(
            (
                "Homework Solutions",
                ROOT / "solution" / "homework.sql",
                range(8, 15)
            )
        )

    missing_file = False

    for group, file_path, question_numbers in assignments:

        if not file_path.exists():
            missing_file = True

        correct, incorrect, unanswered = grade_assignment(
            group,
            file_path,
            question_numbers
        )

        total_correct += correct
        total_incorrect += incorrect
        total_unanswered += unanswered

    display_score(
        total_correct,
        total_incorrect,
        total_unanswered
    )

    if missing_file or total_incorrect > 0 or total_unanswered > 0:
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()