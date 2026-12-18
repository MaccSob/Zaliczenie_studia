import random
from time import perf_counter


def szukaj_liniowo(lista, szukane):
    n = len(lista)
    for i in range(n):
        if lista[i] == szukane:
            return i

    return -1


def szukaj_binarnie(lista, szukane):

    lewy = 0
    prawy = len(lista) - 1

    while lewy <= prawy:
        srodek = (lewy + prawy) // 2

        if szukane == lista[srodek]:
            return srodek

        elif szukane <= lista[srodek]:
            prawy = srodek - 1

        elif szukane > lista[srodek]:
            lewy = srodek + 1

    return -1


def zmierz(funkcja, lista, szukane_liczby):
    pocz = perf_counter()
    for x in szukane_liczby:
        funkcja(lista, x)
    kon = perf_counter()

    return kon - pocz


def zmierz_najlepszy(funkcja, lista, szukane_liczby, powtorzenia):
    wyniki = []

    for i in range(powtorzenia):
        wyniki.append(zmierz(funkcja, lista, szukane_liczby))  
    return min(wyniki)

def szukaj_w_zbiorze(zbior, szukane):
    if szukane in zbior:
        return True
    else:
         return False

def szukaj_w_slowniku(slownik, szukane):
    if szukane in slownik:
        return True
    else:
         return False

moja_lista = [1, 3, 5, 7, 9, 11]
inna_lista = []
kolejna_lista = [5]
czwarta_lista = [2, 4]


def testy_brzegowe():
    assert szukaj_liniowo(moja_lista, 7) == 3
    assert szukaj_binarnie(moja_lista, 7) == 3
    assert szukaj_liniowo(moja_lista, 1) == 0
    assert szukaj_binarnie(moja_lista, 1) == 0
    assert szukaj_liniowo(moja_lista, 11) == 5
    assert szukaj_binarnie(moja_lista, 11) == 5
    assert szukaj_liniowo(moja_lista, 4) == -1
    assert szukaj_binarnie(moja_lista, 4) == -1
    
    assert szukaj_liniowo(inna_lista, 15) == -1
    assert szukaj_binarnie(inna_lista, 15) == -1
    
    assert szukaj_liniowo(kolejna_lista, 5) == 0
    assert szukaj_binarnie(kolejna_lista, 5) == 0
    assert szukaj_liniowo(kolejna_lista, 3) == -1
    assert szukaj_binarnie(kolejna_lista, 3) == -1
    
    assert szukaj_liniowo(czwarta_lista, 2) == 0
    assert szukaj_binarnie(czwarta_lista, 2) == 0
    assert szukaj_liniowo(czwarta_lista, 4) == 1
    assert szukaj_binarnie(czwarta_lista, 4) == 1
    assert szukaj_liniowo(czwarta_lista, 1) == -1
    assert szukaj_binarnie(czwarta_lista, 1) == -1
    assert szukaj_liniowo(czwarta_lista, 3) == -1
    assert szukaj_binarnie(czwarta_lista, 3) == -1
    assert szukaj_liniowo(czwarta_lista, 5) == -1
    assert szukaj_binarnie(czwarta_lista, 5) == -1
    
    
testy_brzegowe()  
print("testy OK")



for n in [1_000, 10_000, 100_000]:
    dane = random.sample(range(10 * n), n)
    posortowane = sorted(dane)
    lista_szukanych = random.sample(range(10 * n), 1000)  
    zbior = set(dane)
    slownik = dict.fromkeys(dane)
    for x in lista_szukanych:
        idx_bin = szukaj_binarnie(posortowane, x)
        jest_bin = idx_bin != -1
        jest_lin = szukaj_liniowo(dane, x) != -1
        jest_zbior = szukaj_w_zbiorze(zbior, x)
        jest_slow = szukaj_w_slowniku(slownik, x)
        assert jest_bin == jest_lin == jest_zbior == jest_slow, f"błąd dla n={n}, x={x}"
        if idx_bin != -1:
            assert posortowane[idx_bin] == x, f"zły indeks dla n={n}, x={x}"
        
    t_zbior = zmierz_najlepszy(szukaj_w_zbiorze, zbior, lista_szukanych, 3)
    t_slownik = (zmierz_najlepszy(szukaj_w_slowniku, slownik, lista_szukanych, 3))
    t_liniowy =(zmierz_najlepszy(szukaj_liniowo, dane, lista_szukanych, 3))
    t_binarny = (zmierz_najlepszy(szukaj_binarnie, posortowane, lista_szukanych, 3))
    print(n, t_zbior, t_slownik, t_liniowy, t_binarny)







                 
