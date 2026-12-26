# Etap 2: złożenie i symulacja ruchu

> **Aktualizacja:** śruby 400 mm, nowe limity przyspieszeń i naciąg są w `ETAP_7_400mm_i_szybkosc.md`. Wartości poniżej zostają do porównania.

> **Uwaga:** etap 6 poprawił część tych danych. Obowiązuje `ETAP_6_double_check.md`.

Plik: `zlozenie_v2.FCStd` (172 bryły). Skrypt: `symulacja.py`. Widoki: `raport/widoki`.

## Jak liczyłem
- 288 położeń X/Y, 17 położeń stołu w Z i skrajne X dla 16 położeń Y.
- Kolizje: część wspólna brył. Luzy: najmniejsza odległość brył.
- Głowicę i dmuchawy przyjąłem jako prostopadłościany, więc wynik jest ostrożny.
- Nie ma w tym przewodów, ugięć, odchyłek druku ani nieznanej bryły BLTouch.

## Wynik: 0 kolizji w całym zakresie
![Pole robocze](pole_robocze.png)

| Zakres | Wartość |
|---|---|
| X dyszy | 0..310 mm, cały stół |
| Y dyszy | 8,7..304,4 mm, czyli 295,7 z 310 mm |
| Z | 287,5 mm mechanicznie, proponuję 280 mm |

Usunięcie doku Klicky nie zwiększa pola. X i tak obejmuje cały stół, a Y ograniczają mocowania pasków.

## Najmniejsze luzy (wersja 2.1)
| Luz | Miejsce | Kiedy |
|---|---|---|
| 1,1 mm | głowica – uchwyt krańcówek | bazowanie X=0, Y=304 |
| 2,0 mm | uchwyty gantry – zderzaki przednie | Y=9 |
| 2,1 mm | uchwyty gantry – paski | stale |
| 2,15 mm | belka – tylne paski, z obu stron | stale |
| 2,7 mm | tylne ramię Z – tylne łożysko | stół u góry |
| 3,0 mm | rolka gantry – mocowanie FR | Y=9 |
| 3,0 mm | uchwyty gantry – tylne silniki | Y=304 |

**Sprostowanie:** podany wcześniej luz 0,46 mm między belką a paskiem był błędem symulacji. Przedni pasek kończy się na rolce i nie sięga belki. Prawdziwy najmniejszy odstęp wynosił 1,55 mm, a po przesunięciu belki o 0,6 mm jest 2,15 mm. Zmieniły się tylko oba uchwyty gantry, zakres ruchu został ten sam.

## BLTouch po prawej stronie głowicy
Przyjąłem x_offset ok. +20 mm i zapas 20 mm za prawą krawędzią głowicy.
- Przy X=310 zostają co najmniej 4 mm do mocowania FR (z przodu) i 18 mm do uchwytu gantry.
- Uchwyt krańcówek jest po lewej, więc sonda go nie sięga.
- Trzpień wysunięty 5 mm pod dyszę nie zahacza o żadną część poza stołem.
- Punkty z_tilt i siatka są w `printer_cfg_propozycje.txt`.

## Bezpieczeństwo
| Ryzyko | Co jest w projekcie | Co zrobić |
|---|---|---|
| Uderzenie w silniki i rolki | zderzaki łapią wózki ok. 1,5 mm za krańcem programowym, styk części byłby po 3 mm | ustaw zderzaki po montażu i sprawdź ręką |
| Zgubione kroki | zderzak przejmuje wózek, nie pasek | sterownik nie zna położenia: zatrzymaj wydruk i zbazuj ponownie |
| Opadanie stołu po wyłączeniu | śruba Tr8x8 ma duży skok i sama nie blokuje | przy ciężkim wydruku zjedź stołem na dół przed wyłączeniem silników |
| Zerwanie magnesów | stół dociskają sprężyny, ok. 40 N na kulę | przy uderzeniu dyszy w stół docisk ustąpi dopiero przy większej sile, więc pierwsze bazowanie rób z ręką na wyłączniku; potem powtórz z_tilt |
| ASA przy silnikach | mięknie w okolicach 95–100 °C (typowo) | trzymaj silniki poniżej ok. 70 °C; zmierz po godzinie druku w zamkniętej komorze |
| Stół 110 °C | narożniki ASA dotykają profilu, a nie płyty | nie skracaj sprężyn do zera |
| 48 V | jest poniżej 60 V, ale zwarcie daje duży prąd | bezpiecznik na linii 48 V, uziemiona rama, wtyczek silników nie rozłączaj pod napięciem |

Temperatury i zachowanie stołu to szacunki, nie pomiary.
