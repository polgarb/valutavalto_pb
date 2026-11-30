from mnb import Mnb


def atvaltas_szamitas_pb(osszeg, forras_arfolyam, forras_egyseg, cel_arfolyam, cel_egyseg):
    forint_ertek = osszeg * (forras_arfolyam / forras_egyseg)
    eredmeny = forint_ertek / (cel_arfolyam / cel_egyseg)
    return round(eredmeny, 2)


class ValutaValtoPB:
    def __init__(self):
        self.kliens = Mnb()
        self.arfolyamok = {"HUF": 1.0}
        self.egysegek = {"HUF": 1}
        self.datum = ""
        self.valutak = ["HUF"]

    def adatok_betoltese(self):
        elerheto_valutak = self.kliens.get_currencies()
        napi_adatok = self.kliens.get_current_exchange_rates()

        self.datum = str(napi_adatok.date)
        self.arfolyamok = {"HUF": 1.0}
        self.egysegek = {"HUF": 1}

        for r in napi_adatok.rates:
            self.arfolyamok[r.currency] = float(r.rate)

        szurt_valutak = ["HUF"]
        kulfoldi_valutak = []
        for v in elerheto_valutak:
            if v in self.arfolyamok and v not in szurt_valutak:
                szurt_valutak.append(v)
                kulfoldi_valutak.append(v)

        if kulfoldi_valutak:
            egyseg_adatok = self.kliens.get_currency_units(kulfoldi_valutak)
            for u in egyseg_adatok:
                self.egysegek[u.currency] = int(u.unit)

        self.valutak = sorted(szurt_valutak)
        return self.valutak

    def valtas(self, osszeg_szoveg, forras, cel):
        osszeg = float(osszeg_szoveg.replace(",", "."))
        if osszeg < 0:
            raise ValueError("Negatív összeg")

        forras_arf = self.arfolyamok[forras]
        forras_egy = self.egysegek.get(forras, 1)
        cel_arf = self.arfolyamok[cel]
        cel_egy = self.egysegek.get(cel, 1)

        return atvaltas_szamitas_pb(osszeg, forras_arf, forras_egy, cel_arf, cel_egy)