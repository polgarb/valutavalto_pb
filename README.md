# MNB Valutaváltó Alkalmazás

**Hallgató:** Polgár Béla  
**Tantárgy:** Szkript nyelvek Python  

## Feladat leírása
A program egy grafikus felülettel rendelkező valutaváltó alkalmazás, amely a Magyar Nemzeti Bank (MNB) hivatalos webszolgáltatásán keresztül kérdezi le az aktuális devizaárfolyamokat. A felhasználó megadhatja az átváltani kívánt összeget, két lenyíló menüből kiválaszthatja a forrás- és a célvalutát, valamint a `⇅` gombbal egy kattintással meg is cserélheti őket. A program a hivatalos középárfolyamok és devizaegységek figyelembevételével kiszámítja és megjeleníti az átváltott értéket.

## Indításhoz szükséges modulok telepítése
A program futtatásához az `mnb` külső csomag telepítése szükséges:
```bash
pip install mnb