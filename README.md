# Zadanie 4 – Inferenčný útok

Na spustenie stačí Python 3, bez ďalších knižníc.

```bash
python app.py
```

Aplikácia funguje v termináli. Možnosť 4 spustí útok. Možnosť 5 zmení ochranu:
0 = bez ochrany, 1 = minimálna skupina, 2 = obe ochrany.
V každom režime je možné spustiť útok znova. Možnosti 1–3 slúžia na verejný zoznam,
ručné agregačné dotazy a pokus o priamy plat.

Testy: `python test_app.py`.

Všetky údaje sú fiktívne. Databáza sa vytvára v pamäti. História ručných dotazov
sa resetuje pri výbere režimu a experiment používa vlastnú históriu. Ide iba o
lokálnu simuláciu, nie o zabezpečenie reálnych databáz.

Pred odovzdaním nahraj zdrojové súbory na Git a doplň odkaz podľa pokynov vyučujúceho.
