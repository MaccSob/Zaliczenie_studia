# Porównanie wydajności wyszukiwania danych

Praca projektowa: opracowanie i przetestowanie rozwiązania problemu programistycznego z wykorzystaniem algorytmów i struktur danych, wraz z oceną wyników i uzasadnieniem doboru metod.

## Problem

Sprawdzenie, czy dany element znajduje się w dużym zbiorze liczb całkowitych. Program porównuje cztery metody pod względem czasu działania.

## Porównywane metody

| Metoda | Struktura danych | Złożoność czasowa |
| --- | --- | --- |
| Wyszukiwanie liniowe (własna implementacja) | lista | O(n) |
| Wyszukiwanie binarne (własna implementacja) | posortowana lista | O(log n) |
| Zbiór | `set` | średnio O(1) |
| Słownik | `dict` | średnio O(1) |

## Uruchomienie

Wymagany jest Python 3. Program używa tylko biblioteki standardowej (`random`, `time`), więc nie trzeba niczego instalować.

```
python main.py
```

Program najpierw wykonuje testy poprawności (wypisuje `testy OK`), a potem mierzy czas 1000 wyszukiwań dla n = 1 000, 10 000 i 100 000. Pomiar dla n = 100 000 trwa kilkadziesiąt sekund, głównie przez wyszukiwanie liniowe.

## Format wyniku

Każdy wiersz wyniku to:

```
n  czas_set  czas_dict  czas_liniowe  czas_binarne
```

Czasy podane są w sekundach (najlepszy z 3 pomiarów).

## Testy

- przypadki brzegowe dla wyszukiwania liniowego i binarnego (lista pusta, jeden element, dwa elementy, pierwszy i ostatni element, element nieobecny),
- porównanie wszystkich czterech metod na danych losowych oraz sprawdzenie, czy indeks zwrócony przez wyszukiwanie binarne wskazuje szukaną liczbę.

## Opis pracy

Pełny opis z wynikami, wnioskami i uzasadnieniem doboru metod znajduje się w pliku PDF przekazanym do zaliczenia.
