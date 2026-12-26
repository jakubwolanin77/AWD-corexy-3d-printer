# Etap 12: finalna kontrola, śruby M5, serwis i dynamika

**Wynik:** drukarkę da się złożyć w kolejności z `INSTRUKCJA_MONTAZU.pdf`. Finalny model nie ma kolizji w całym ruchu X, Y i Z. Wszystko to **model CAD i obliczenia**, nie próba na maszynie. **[S]** = szacunek.

![](widoki_final/01_izo_przod.png)
![](widoki_final/02_izo_tyl.png)

## 1. Czy da się to złożyć
Każdą część wsuwałem w modelu co 3 mm przy już założonych sąsiadach. Przy śrubach sprawdziłem miejsce na łeb Ø9 i klucz 4 mm. Końcowy przebieg: **0 problemów**.

| Część | Sprawdzone | Wynik | Poprawka |
|---|---|---|---|
| Rama | kątowniki kontra nowe części | 9 kątowników koliduje | nie zakładaj ich, lista w instrukcji |
| Silniki Z | wsuwanie od środka, klucz | z boku tylko 27,5 mm na klucz | 4 × M5x14 z łbem kulistym |
| FL, T22, FR, T23 | kolejność | części się zasłaniają | jedna możliwa kolejność, kroki 7–9 |
| Górne łożyska Z | wsuwanie od środka | prawe blokuje T23 | prawe po T23 |
| Śruby Tr8 | od góry przez łożysko | wolne | potrzeba 41 cm nad łożyskiem |
| Sanie RL i RR | dostęp do blokady | śruby od spodu były trudno dostępne | teraz od góry |
| Stół | opuszczanie na kule | szpilek nie założysz po opuszczeniu | szpilki najpierw, sprężyny od dołu |
| Nóżki | kolejność | przeszkadzają klockowi szyn Z | po ustawieniu szyn Z |
| Tylny płaskownik | kolizje | zahaczał o boczne | ścięte rogi, 3 mm miejsca pod uchwytami 48 V i 5 V |
| Elektronika | klucz, wyjmowanie płyty wentylatorów | wolne | – |

**Tego nie sprawdziłem w modelu:** nakrętek T i podkładek jako osobnych brył, wtyczek i przewodów poza wiązkami ruchomymi, zakładania paska na rolki gantry ani ręki z kluczem w ciasnych miejscach.

## 2. Śruby
Wszystko, co projektuję, jest na M5 z imbusem. Zostały tylko wyjątki wymuszone przez kupne części (silniki, wózki, szyny, płyta głowicy, krańcówki, elektronika). Tabela sum i wyjątków: instrukcja, część 3.
- Łeb kulisty ISO 7380 jest w 5 miejscach: 4 z boku silników Z i 1 w T22.
- Używane długości: 12, 14, 16, 20, 30, 35, 40 i 45 mm.
- Zniknęły M8 w nóżkach, M5x25 i M3 w płycie wentylatorów.

## 3. Serwis i wygląd
| Czynność | Jak teraz |
|---|---|
| Naciąg pasków | jeden klucz 4 mm, 2 śruby od tyłu i 4 od góry, nic nie zdejmujesz |
| Odczyt naciągu | podziałka 1 mm i wskaźnik na obu tylnych mocowaniach |
| Wymiana paska | wysuwasz 4 kliny na boki, głowica zostaje |
| Silnik FR | 4 śruby M3 |
| Silnik FL | najpierw T22 |
| Silniki RL, RR | sanie wychodzą do przodu z silnikiem |
| Rolka T23 | oś wychodzi do góry; T22 zdejmujesz w całości |
| Elektronika | płyta wentylatorów na 4 śrubach, sterowniki zostają |

- Fazy 1 mm, grawerowane kody (RL, FR, Z1…) i wersja V3 głębokie na 0,5 mm. Strzałka przodu na saniach RL i RR.
- Z przyszłą pleksą naciąg wymaga zdejmowanego panelu w górnej części tyłu, a blokada zdejmowanej góry komory.
- Tylne mocowania wystają teraz o 6 mm bardziej: 42 mm z lewej, 38 mm z prawej.

## 4. Dynamika od nowa
| | Bez płaskowników | 4 boczne | **Finał: 4 boczne i tylny** |
|---|---|---|---|
| Sztywność ramy na wysokości gantry, X | 64 N/mm | 66 | **121** |
| Sztywność, Y | 51 N/mm | 1668 | **1668** |
| Najniższe kołysanie, Y | 12 Hz | 32 Hz | **32 Hz** |
| Najniższe kołysanie, X | 14 Hz | 15 Hz | **ok. 18 Hz** |
| Ruch ramy w Y przy 15 000 mm/s² | 0,64 mm | 0,02 mm | **0,02 mm** |
| Ruch ramy w X przy 15 000 mm/s² | 0,16 mm | 0,15 mm | **0,14 mm** |

**Co z tego wynika:**
- W Y rama przestała być problemem.
- **Słabszy jest teraz kierunek X.** Tylny płaskownik podwaja sztywność statyczną, ale szczytowy ruch przy 15 000 maleje mało. Przy 8000 spada z 0,10 do 0,07 mm.
- Tylna pleksa 3 mm przykręcona do ramy da w X mniej więcej tyle samo co płaskownik [S].
- Wynik w X zależy od sztywności kątowników. Dla słabszych sztywność spada do 64 N/mm, dla lepszych rośnie do 157.
- Z wydrukiem 2 kg: Y 30 Hz, X 17 Hz.

**Poprawka do wcześniejszych etapów:** ugięcia w X liczyłem z całą masą bramy (1,05 kg). W X jeździ tylko głowica, ok. 0,45 kg [S]. Statyczne ugięcie ramy w X to teraz 0,03 mm przy 8000 i 0,06 mm przy 15 000.

**Mocowania silników po zmianach, przy 40 N na odcinek paska:**

| Mocowanie | Ugięcie przy kole | Przed etapem 12 |
|---|---|---|
| RL | 0,021 mm | 0,022 mm |
| FL | 0,051 mm | 0,050 mm |
| FR | 0,111 mm | 0,110 mm |
| T22 | 0,132 mm | 0,130 mm |
| T23 | 0,033 mm | 0,032 mm |

RR po zmianie osobno nie liczyłem. Ma ten sam układ sań i blokady co RL.

**Nóżki:** śruba M5x45 zamiast M8 ma ok. 4300 N/mm w bok [S], dużo więcej niż guma, więc nic nie pogarsza. Masa całości ok. 19,8 kg [S], ok. 48 N na nóżkę. Drukarka zaczęłaby się przewracać przy 5,7 m/s² całej maszyny, a brama przy 24 000 mm/s² daje 1,3.

### Limity
Zostają bez zmian. Finalny model ich nie podnosi, bo ogranicza je naciąg, stół i kierunek X.

| | Start | Jakość | Szybkość |
|---|---|---|---|
| `max_accel` | 3000 | 8000 | 15 000 |
| wydruk powyżej 2 kg | 3000 | 5000 | 8000 |
| `max_velocity` | 300 | 300 | 500 |
| `square_corner_velocity` | 5 | 5 | 8 |

- Nie przekraczaj 80% niższego z limitów zmierzonych input shaperem.
- 20 000 próbuj dopiero ze wszystkimi płaskownikami, po nowym pomiarze i teście gubienia kroków.

**Strojenie, w tej kolejności:** naciąg 50 Hz, input shaper X i Y na docelowych nóżkach, test gubienia kroków, limit przyspieszenia, pressure advance, przepływ, na końcu prędkości ścian. Szczegóły: `ETAP_6_double_check.md`, rozdział 7.

## 5. Co się zmieniło w plikach
| Folder | Zmiana | Stary wydruk |
|---|---|---|
| `parts_v2`: sanie i wsporniki RL, RR | blokada od góry, podziałka | **wydrukuj od nowa** |
| `parts_v2`: FL, FR, t022, t023 | fazy i kody | pasuje, jeśli był z etapu 6 lub nowszy |
| `parts_v2`: uchwyty gantry | bez zmian, **wstrzymane do pomiaru belki** | – |
| `os_Z`: silniki i łożyska; `os_Z_400` | fazy i kody | pasuje, jeśli był z etapu 7 lub nowszy |
| `pasek_X/klin_paska` | nowy, zamiast `podkladka_paska` | **wydrukuj od nowa** |
| `krancowki` | fazy i kody | pasuje |
| `elektronika`: taca, płyta wentylatorów, dystans 5 | M5 zamiast M3 | **wydrukuj od nowa** |
| `elektronika/zasilacz_wspornik_L` | gniazdo łba, inna śruba | **wydrukuj od nowa** |
| `elektronika`: Pi, 5 V, `wspornik_P` | kody | pasuje |
| `kable/przepust_polowka_*` | M5 zamiast M3 | **wydrukuj od nowa** |
| `nozki`: góra i dół | M5 zamiast M8 | **wydrukuj od nowa** |

**Przeniesione do `nieaktualne`:** `os_Z_350`, `podkladka_paska`, stare tabele śrub. Jedna finalna lista druku jest na końcu instrukcji.

## 6. Do sprawdzenia u Ciebie
1. **Belka karbonowa:** długość i otwory. Bez tego nie drukuj uchwytów gantry.
2. **Rolki gantry:** w modelu tylne są zębate i dotyka ich grzbiet paska, a przednie są gładkie i dotykają ich zęby. Powinno być odwrotnie. Zobacz, jak jest na maszynie.
3. Rozstaw otworów w płaskownikach zmierz na złożonej ramie, zanim wywiercisz drugi otwór.
4. Rezystancja grzałki stołu, zanim podłączysz ją do płyty.

## 7. Jak sprawdzałem
| Kontrola | Wynik |
|---|---|
| Szczelność STL i 3MF, nakładanie, pasowanie | 0 błędów w 8 folderach |
| Ruch XY, 288 położeń | 0 kolizji |
| Cały skok Z i głowica nad stołem | 0 kolizji |
| Wiązki, elektronika, płaskowniki, nóżki w ruchu, 53 268 porównań | 0 kolizji |
| Montaż krok po kroku | 0 problemów |

Najmniejsze odstępy w ruchu: głowica do uchwytu krańcówek 1,1 mm w miejscu bazowania, uchwyty gantry do zderzaków 2,0 mm w skrajnym położeniu, pasek do uchwytu 2,1 mm. Kody i podziałkę poprawiałem jeszcze po kontrolach ruchu. To tylko wgłębienia, więc odstępów nie zmniejszają.

Skrypty: `montaz12.py`, `dyn12.py`, `sym_kable.py`, `symulacja.py`, `styl12.py`, `grafiki.py`, `pdf_instrukcja.py`.
