-- Write one SQL statement beneath each prompt. Each starts from the original data.

-- Q8
-- Show name and gold for anyone who can afford a Shield (120 gold). Order by gold descending, then name alphabetically.
SELECT name, gold FROM characters WHERE gold >= 120 ORDER BY gold DESC, name ASC;

-- Q9
-- Show just the names of Archers below level 5.
SELECT name FROM characters WHERE role = 'Archer' AND level < 5;

-- Q10
-- Add a Torch to items for 15 gold. Let SQLite choose the id.
INSERT INTO items (name, price) VALUES ('Torch', 15);

-- Q11
-- Raise every Knight by one level. Keep everyone else unchanged.
UPDATE characters SET level = level + 1 WHERE role = 'Knight';

-- Q12
-- Remove only the Potion stack belonging to character 4 (item 1). Keep the item in the shop.
DELETE FROM inventory WHERE character_id = 4 AND item_id = 1;

-- Q13
-- Bonus: Show each role and its total gold, alphabetically by role.
SELECT role, SUM(gold) FROM characters GROUP BY role ORDER BY role;

-- Q14
-- Bonus: List Arthur's item names and quantities, alphabetically by item name. Use character id 1.
SELECT items.name, inventory.quantity
FROM inventory JOIN items ON inventory.item_id = items.id
WHERE inventory.character_id = 1 ORDER BY items.name;
