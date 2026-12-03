from databaza import vytvor_databazu


# Režim 0 = bez ochrany, 1 = minimálna skupina, 2 = obe ochrany.
def dotaz(db, agregacia, oddelenie, max_vek, rezim, historia):
    # Používateľ nesmie zadávať vlastné SQL ani vybrať stĺpec plat.
    if agregacia == 'COUNT':
        vyraz = 'COUNT(*)'
    elif agregacia == 'AVG':
        vyraz = 'AVG(plat)'
    elif agregacia == 'SUM':
        vyraz = 'SUM(plat)'
    else:
        print('Zamietnuté: povolené sú len COUNT, AVG a SUM.')
        return None

    podmienky = ' FROM zamestnanci WHERE 1 = 1'
    parametre = []

    if oddelenie != '':
        podmienky += ' AND oddelenie = ?'
        parametre.append(oddelenie)
    if max_vek is not None:
        podmienky += ' AND vek <= ?'
        parametre.append(max_vek)

    sql = 'SELECT ' + vyraz + podmienky
    print('\nSQL:', sql)
    print('Parametre:', parametre)

    # Zistíme ID zamestnancov, ktorých sa dotaz týka.
    riadky = db.execute('SELECT id' + podmienky, parametre).fetchall()
    skupina = set()
    for riadok in riadky:
        skupina.add(riadok[0])

    # Ochrana 1: skupina musí mať aspoň 3 osoby.
    if rezim >= 1 and len(skupina) < 3:
        print('Zamietnuté: príliš malá skupina.')
        return None

    # Ochrana 2: skupiny sa nesmú líšiť len o jednu osobu.
    if rezim == 2:
        for stara_skupina in historia:
            rozdiel = skupina.symmetric_difference(stara_skupina)
            if len(rozdiel) == 1:
                print('Zamietnuté: príliš podobný dotaz.')
                return None

    vysledok = db.execute(sql, parametre).fetchone()[0]
    historia.append(skupina)
    print('Výsledok:', vysledok)
    return vysledok


def zobraz_zamestnancov(db):
    # Verejný zoznam neobsahuje stĺpec plat.
    sql = 'SELECT id, meno, oddelenie, vek FROM zamestnanci'
    print('\nID | Meno | Oddelenie | Vek')
    for riadok in db.execute(sql):
        print(*riadok, sep=' | ')


def utok(db, rezim):
    # Každý experiment začína s prázdnou históriou.
    historia = []
    print('\nCieľ: Michal, IT, 35 rokov')
    print('Dotaz 1: súčet platov celého oddelenia IT')
    prvy = dotaz(db, 'SUM', 'IT', None, rezim, historia)
    print('\nDotaz 2: súčet platov IT bez Michala')
    druhy = dotaz(db, 'SUM', 'IT', 34, rezim, historia)

    if prvy is None or druhy is None:
        print('\nÚtok zablokovaný, plat sa nepodarilo odvodiť.')
        return None

    plat = prvy - druhy
    print('\nOdvodený plat:', prvy, '-', druhy, '=', plat, 'EUR')
    return plat


def main():
    db = vytvor_databazu()
    rezim = 0
    historia = []
    nazvy_rezimov = ['bez ochrany', 'minimálna skupina', 'obe ochrany']

    print('BIAKS - Simulácia inferenčného útoku')
    while True:
        print('\nAktuálna ochrana:', nazvy_rezimov[rezim])
        print('1 - Zobraziť zamestnancov')
        print('2 - Agregačný dotaz')
        print('3 - Skúsiť priamy dotaz na plat')
        print('4 - Spustiť inferenčný útok')
        print('5 - Zmeniť ochranu')
        print('0 - Koniec')
        volba = input('Vyber možnosť: ')

        if volba == '1':
            zobraz_zamestnancov(db)
        elif volba == '2':
            agregacia = input('COUNT, AVG alebo SUM: ').strip().upper()
            oddelenie = input('IT, HR, Financie, Marketing, Logistika, Obchod (Enter = všetky): ').strip()
            vek = input('Maximálny vek (Enter = bez limitu): ').strip()
            if vek == '':
                max_vek = None
            elif vek.isdecimal() and len(vek) <= 3 and int(vek) <= 120:
                max_vek = int(vek)
            else:
                print('Zadaj platný vek od 0 do 120.')
                continue
            dotaz(db, agregacia, oddelenie, max_vek, rezim, historia)
        elif volba == '3':
            dotaz(db, 'plat', '', None, rezim, historia)
        elif volba == '4':
            utok(db, rezim)
        elif volba == '5':
            print('0 - Bez ochrany, 1 - Minimálna skupina, 2 - Obe ochrany')
            novy_rezim = input('Režim: ')
            if novy_rezim in ['0', '1', '2']:
                rezim = int(novy_rezim)
                historia = []
            else:
                print('Neplatný režim.')
        elif volba == '0':
            break
        else:
            print('Neplatná možnosť.')
    db.close()


if __name__ == '__main__':
    main()
