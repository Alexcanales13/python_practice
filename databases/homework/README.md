# The travelling merchant

A merchant needs a customer list, a new shop item and a corrected inventory. Write Q8–Q12 in homework.sql. Each task starts from the original data. Q13–Q14 are optional.

1. Keep the numbered comments. Write one statement under each prompt.
2. Before each change, try a SELECT in the console and predict how many rows will change.
3. Save your file. From the databases folder in PowerShell, run `python check.py homework`. Five correct answers completes the required work if Q8–Q12 all pass.
4. Submit homework.sql and short answers to the questions below as SQL comments beginning with two dashes.

**Explain your decisions**

- Why does a customer with exactly 120 gold belong on the Shield list?
- What could go wrong if you removed every row with item_id = 1?
- How would you distinguish two players who both chose the name Robin?

**Hint** — A Potion stack is one inventory row. Removing that row leaves the shop listing in items intact.
