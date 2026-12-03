from databaza import vytvor_databazu
from app import dotaz, utok

# Jednoduché kontroly pomocou assert.
db = vytvor_databazu()
assert dotaz(db, 'COUNT', '', None, 0, []) == 30
assert dotaz(db, 'AVG', 'IT', None, 0, []) == 2300
assert dotaz(db, 'plat', '', None, 0, []) is None
assert dotaz(db, 'SUM', 'IT', 25, 1, []) is None
assert utok(db, 0) == 2700
assert utok(db, 1) == 2700
assert utok(db, 2) is None
historia = []
assert dotaz(db, 'SUM', 'IT', 34, 2, historia) == 8800
assert dotaz(db, 'SUM', 'IT', None, 2, historia) is None
db.close()
print('\nVšetkých 9 kontrol prešlo.')
