# Instructor guide | 55 minutes

| Minutes | Activity | Check for understanding |
| --- | --- | --- |
| 0–5 | Show the roster and ask Alex to pick two heroes by hand. | Can he point to a row, a column and a unique key? |
| 5–15 | Run the recruitment example. Change one condition at a time. | Ask why Kai fails even though he is level 12. He has only 80 gold. |
| 15–28 | Have Alex complete Q1–Q4. | Ask him to explain why Arthur qualifies at exactly level 10. |
| 28–40 | Register Nova, award gold, reopen the console and remove Nova. | Have him read the matching rows aloud before each write. |
| 40–50 | Alex completes Q5–Q7 without copying the demo. | Check for a relative increase and a WHERE on the id. |
| 50–55 | Exit ticket and homework. | Ask Alex to explain what persists when the program closes. |

For a shorter class, stop after Q4. Save relationships for the next session.

## Quick checks

- Q1 returns six rows. Q2 returns Merlin, Kai, Arthur. Q3 returns Merlin and Luna. Q4 returns Potion and Map.
- Q5 inserts Alex at id 7. Q6 leaves Robin with 150 gold. Q7 leaves five characters.
- Q8 returns Merlin, Arthur, Luna, Robin. Q9 returns Iris. Q10 inserts Torch. Q11 raises Arthur and Kai to 11 and 13. Q12 removes Luna's stack only.
- Q13 totals are Archer 120, Knight 330, Mage 750. Q14 returns Potion 2 and Shield 1.
- Homework explanations should mention inclusive comparison, other players' stacks and unique ids.

The checker compares results on one dataset. Review the SQL to spot hard-coded answers or missing ORDER BY clauses that happen to return the right order. Run `python check.py solution` from the databases folder to verify both answer keys.
