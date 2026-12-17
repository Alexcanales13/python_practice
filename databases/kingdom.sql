PRAGMA foreign_keys = ON;

CREATE TABLE characters (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    level INTEGER NOT NULL CHECK (level >= 1),
    gold INTEGER NOT NULL CHECK (gold >= 0)
);

INSERT INTO characters (id, name, role, level, gold) VALUES
    (1, 'Arthur', 'Knight', 10, 250),
    (2, 'Merlin', 'Mage', 15, 500),
    (3, 'Robin', 'Archer', 8, 120),
    (4, 'Luna', 'Mage', 6, 250),
    (5, 'Kai', 'Knight', 12, 80),
    (6, 'Iris', 'Archer', 3, 0);

CREATE TABLE items (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    price INTEGER NOT NULL CHECK (price >= 0)
);

INSERT INTO items VALUES
    (1, 'Potion', 20), (2, 'Shield', 120),
    (3, 'Bow', 90), (4, 'Staff', 300), (5, 'Map', 50);

CREATE TABLE inventory (
    character_id INTEGER REFERENCES characters(id) ON DELETE CASCADE,
    item_id INTEGER REFERENCES items(id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (character_id, item_id)
) WITHOUT ROWID;

INSERT INTO inventory VALUES
    (1, 2, 1), (1, 1, 2), (2, 4, 1),
    (3, 3, 1), (4, 1, 3), (5, 5, 1);
