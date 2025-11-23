import math

sajtburger_kcal = 297

sportok = {
    "Futás (8 km/h)": 600,
    "Kocogás (lassú)": 450,
    "Úszás (lassú)": 400,
    "Úszás (tempós)": 500,
    "Kerékpározás (közepes)": 480,
    "Gyaloglás (normál tempó)": 250,
    "Gyaloglás (gyors séta)": 300,
    "Erősítő edzés (súlyzós)": 380,
}


class kdz_EdzesTerv:

    def __init__(self, kaloria):
        self.kaloria = kaloria
        self.percek = {}   # edzésnév -> perc

    def hozzaad(self, nev, perc):
        self.percek[nev] = perc


def kdz_perc_kaloriara(kaloria, kcal_ora):
    if kcal_ora <= 0:
        raise ValueError("Az óránkénti kalória érték legyen pozitív!")
    perc = kaloria / (kcal_ora / 60.0)
    return int(math.ceil(perc))


def kdz_terv_osszeallit(kaloria):
    terv = kdz_EdzesTerv(kaloria)
    for nev, kcal_ora in sportok.items():
        perc = kdz_perc_kaloriara(kaloria, kcal_ora)
        terv.hozzaad(nev, perc)
    return terv


def kdz_terv_szoveg(terv):
    sorok = []
    for nev, perc in terv.percek.items():
        sorok.append(f"{nev}: {perc} perc")
    return "\n".join(sorok)


def kdz_edzesnevek():
    return list(sportok.keys())
