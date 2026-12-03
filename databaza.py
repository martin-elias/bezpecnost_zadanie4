import sqlite3


def vytvor_databazu():
    # Databáza v pamäti sa pri každom spustení vytvorí odznova.
    db = sqlite3.connect(':memory:')
    db.execute('''
        CREATE TABLE zamestnanci (
            id INTEGER PRIMARY KEY,
            meno TEXT,
            oddelenie TEXT,
            vek INTEGER,
            plat INTEGER
        )
    ''')

    # Všetky údaje sú vymyslené.
    zamestnanci = [
        (1, 'Peter', 'IT', 25, 1800),
        (2, 'Martin', 'IT', 28, 2100),
        (3, 'Jana', 'IT', 30, 2300),
        (4, 'Lucia', 'IT', 32, 2600),
        (5, 'Michal', 'IT', 35, 2700),
        (6, 'Eva', 'HR', 24, 1450),
        (7, 'Tomas', 'HR', 29, 1600),
        (8, 'Anna', 'HR', 31, 1750),
        (9, 'Marek', 'HR', 39, 2000),
        (10, 'Zuzana', 'HR', 43, 2200),
        (11, 'Adam', 'Financie', 26, 1700),
        (12, 'Nina', 'Financie', 33, 2100),
        (13, 'Jakub', 'Financie', 36, 2400),
        (14, 'Maria', 'Financie', 41, 2500),
        (15, 'Pavol', 'Financie', 48, 2900),
        (16, 'Laura', 'Marketing', 23, 1400),
        (17, 'David', 'Marketing', 27, 1700),
        (18, 'Sara', 'Marketing', 30, 1900),
        (19, 'Filip', 'Marketing', 35, 2150),
        (20, 'Ivana', 'Marketing', 42, 2350),
        (21, 'Jozef', 'Logistika', 25, 1350),
        (22, 'Erik', 'Logistika', 28, 1550),
        (23, 'Katarina', 'Logistika', 34, 1800),
        (24, 'Andrej', 'Logistika', 38, 1950),
        (25, 'Veronika', 'Logistika', 46, 2300),
        (26, 'Roman', 'Obchod', 24, 1500),
        (27, 'Monika', 'Obchod', 29, 1850),
        (28, 'Lukas', 'Obchod', 32, 2050),
        (29, 'Simona', 'Obchod', 37, 2450),
        (30, 'Daniel', 'Obchod', 45, 2800)
    ]
    db.executemany('INSERT INTO zamestnanci VALUES (?, ?, ?, ?, ?)', zamestnanci)
    db.commit()
    return db
