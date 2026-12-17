-- Write one SQL statement beneath each prompt. Each starts from the original data.

-- Q1
-- Show name and role for everyone, ordered by id.
SELECT name, role FROM characters ORDER BY id;

-- Q2
-- Show name and level for level 10 or higher, highest level first.
SELECT name, level FROM characters WHERE level >= 10 ORDER BY level DESC;

-- Q3
-- Show name and gold for Mages with at least 250 gold, richest first.
SELECT name, gold FROM characters WHERE role = 'Mage' AND gold >= 250 ORDER BY gold DESC;

-- Q4
-- List the two cheapest items. Show name and price, cheapest first.
SELECT name, price FROM items ORDER BY price LIMIT 2;

-- Q5
-- Add Alex, a level 1 Knight with 100 gold. Let SQLite choose the id.
INSERT INTO characters (name, role, level, gold) VALUES ('Alex', 'Knight', 1, 100);

-- Q6
-- Give only Robin (id 3) 30 more gold.
UPDATE characters SET gold = gold + 30 WHERE id = 3;

-- Q7
-- Remove Iris (id 6) from the practice roster.
DELETE FROM characters WHERE id = 6;
