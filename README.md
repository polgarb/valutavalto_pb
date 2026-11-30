# MNB Valutaváltó

## Hallgató
Polgár Béla - TGQ8K5

## Feladat leírása
Egyszerű grafikus valutaváltó alkalmazás, amely az MNB napi középárfolyamait használja. A beírt összeget a két lenyíló menüben kiválasztott valuta között váltja át, a nyíl gombbal pedig meg lehet cserélni a két pénznemet.

## Indításhoz szükséges modul
```
pip install mnb
```

## Modulok és függvények

### Tanult modulok
- `tkinter` (`ttk`, `messagebox`): az ablak, a gombok, a lenyíló menük és a hibaüzenetek kezelése (`Tk`, `Label`, `Entry`, `Button`, `Frame`, `Combobox`, `bind`, `command`)
- `datetime`: a lekérdezés időpontjának kiírása (`now()`, `strftime()`)

### Bemutatandó modul
- `mnb`: az MNB árfolyamok lekérdezése
- `get_currencies()`
- `get_current_exchange_rates()`
- `get_currency_units()`

### Saját modul
- `valuta_pb.py`
- `atvaltas_szamitas_pb()`: kiszámolja az átváltott összeget az árfolyamok és az egységek alapján

## Osztályok
- `ValutaValtoPB` (`valuta_pb.py`): lekéri és eltárolja az MNB adatokat, és elvégzi az átváltást (`adatok_betoltese`, `valtas`)
- `ValutaApp` (`main.py`): felépíti a grafikus felületet és kezeli a gombnyomásokat (`adatok_inicializalasa`, `valutak_csereje`, `atvaltas_esemeny`)
