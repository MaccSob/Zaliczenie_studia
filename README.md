Porównanie wydajności wyszukiwania
danych w Pythonie - Zaliczenie WSB Merito
Autor: Maciej Sobolewski
Temat pracy projektowej: porównanie wyszukiwania liniowego, binarnego oraz struktur
set i dict, wraz z oceną wyników i uzasadnieniem doboru metod.
Kod źródłowy: github.com/MaccSob/Zaliczenie_studia
1. Cel i problem
Problem: sprawdzenie, czy dany element znajduje się w dużym zbiorze liczb całkowitych
(np. numerów klientów). Cel pracy to porównanie czterech metod pod względem czasu
działania i określenie, kiedy która z nich się opłaca. Rozwiązanie zaimplementowano w
Pythonie.
2. Algorytmy i struktury danych
Metoda Struktura
danych
Złożoność
czasowa
Uwagi
Wyszukiwanie
liniowe
lista (list) O(n) własna implementacja; działa na
danych nieposortowanych
Wyszukiwanie
binarne
posortowana
lista
O(log n) własna implementacja; wymaga
posortowania (jednorazowo O(n
log n))
Zbiór set średnio O(1) tablica haszująca; wbudowany
operator in
Słownik dict średnio O(1) tablica haszująca; operator in
sprawdza klucze
Wyszukiwanie liniowe porównuje po kolei każdy element z szukanym. Wyszukiwanie
binarne w każdym kroku porównuje element środkowy z szukanym i odrzuca połowę listy.
Zbiór i słownik obliczają hasz elementu, z którego wynika miejsce w pamięci, więc nie
przeglądają danych.
1 / 4
3. Opis eksperymentu
• Dane: n różnych losowych liczb całkowitych z zakresu od 0 do 10n (moduł random),
dla n = 1 000, 10 000 i 100 000.
• Szukane: 1000 losowych liczb z tego samego zakresu. Tylko ok. 10% z nich występuje
w danych, więc większość wyszukiwań kończy się wynikiem “brak”. Dla wyszukiwania
liniowego jest to przypadek najgorszy (przegląd całej listy).
• Pomiar: czas wykonania 1000 wyszukiwań (time.perf_counter). Każdy pomiar
powtórzono 3 razy i przyjęto najmniejszy czas, aby ograniczyć wpływ procesów
działających w tle.
• Lista dla wyszukiwania binarnego jest sortowana raz, przed pomiarem. Koszt
sortowania oraz budowy zbioru i słownika nie wchodzi do podanych czasów.
• Wszystkie metody dostają te same szukane liczby w ramach danego n.
4. Testy poprawności
Sam pomiar czasu nie dowodzi, że metody działają poprawnie (np. wyszukiwanie binarne
na nieposortowanej liście zwraca błędne wyniki bez żadnego komunikatu). Dlatego przed
pomiarami wykonywane są testy z użyciem assert:
• przypadki brzegowe dla wyszukiwania liniowego i binarnego: lista pusta, jeden
element, dwa elementy, pierwszy i ostatni element, element nieobecny z lewej, ze
środka i z prawej strony;
• dla każdego n i każdej z 1000 szukanych liczb: zgodność wszystkich czterech metod co
do tego, czy element występuje w danych, oraz sprawdzenie, że indeks zwrócony
przez wyszukiwanie binarne wskazuje szukaną liczbę.
Wszystkie testy zakończyły się powodzeniem.
5. Wyniki
Czas 1000 wyszukiwań w milisekundach (najlepszy z 3 pomiarów), jedno uruchomienie
programu.
n liniowe (ms) binarne (ms) set (ms) dict (ms)
1 000 32,9 1,33 0,067 0,066
10 000 404 2,15 0,085 0,074
2 / 4
n liniowe (ms) binarne (ms) set (ms) dict (ms)
100 000 17 986 3,94 0,114 0,081
Przy n = 100 000 wyszukiwanie binarne było ok. 4500 razy szybsze od liniowego, a zbiór
ok. 160 000 razy.
6. Wnioski i uzasadnienie doboru metod
• Wyszukiwanie liniowe rośnie najszybciej, zgodnie z O(n). Przy 10-krotnie większych
danych czas wzrósł ok. 12 razy, a następnie ok. 44 razy. Drugi wzrost jest większy, niż
wynika ze złożoności; prawdopodobną przyczyną jest pamięć podręczna procesora,
ale nie sprawdzono tego.
• Wyszukiwanie binarne rośnie powoli (1,3 → 2,1 → 3,9 ms), zgodnie z O(log n): każde 10-
krotne zwiększenie danych dokłada tylko kilka kroków porównania.
• Zbiór i słownik mają czas prawie niezależny od n (O(1)) i są do siebie zbliżone, bo oba
opierają się na haszowaniu.
• Wyszukiwanie liniowe jest uzasadnione, gdy dane są nieposortowane i szuka się tylko
raz, bo sortowanie (O(n log n)) kosztowałoby więcej niż jedno przejście.
• Wyszukiwanie binarne opłaca się, gdy listę można posortować raz i szukać
wielokrotnie, a kolejność elementów ma znaczenie.
• Zbiór lub słownik są najlepsze przy wielu wyszukiwaniach, kosztem większego zużycia
pamięci, braku kolejności i wymogu, by elementy dały się haszować. Słownik wybiera
się, gdy do klucza trzeba dołączyć wartość, a zbiór, gdy liczy się tylko obecność
elementu.
Przykład zastosowania: aplikacja synchronizująca mecze z zewnętrznego API musi
sprawdzać, czy dany mecz jest już zapisany. Zbiór identyfikatorów jest tu naturalnym
wyborem.
7. Ograniczenia
• Wyniki pochodzą z jednego komputera i jednego uruchomienia programu; dane są
losowe, więc kolejne uruchomienia dadzą nieco inne czasy (obserwowano wahania
rzędu kilkudziesięciu procent dla wyszukiwania liniowego).
• Pomiar dla set i dict obejmuje także narzut wywołania funkcji w Pythonie, który przy
tak krótkich czasach stanowi dużą część wyniku.
3 / 4
• Nie mierzono zużycia pamięci ani kosztu budowy struktur; informacje o pamięci mają
charakter teoretyczny.
• Nie badano miliona elementów, ponieważ wyszukiwanie liniowe trwałoby zbyt długo.
• Dane to liczby całkowite; dla napisów lub innych typów wyniki mogłyby się różnić.
4 / 4
