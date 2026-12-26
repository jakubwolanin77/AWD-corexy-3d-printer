# Etap 6: niezależna kontrola sztywności, montażu i strojenia

> **Aktualizacja:** śruby 400 mm, nowe limity przyspieszeń i naciąg są w `ETAP_7_400mm_i_szybkosc.md`. Wartości poniżej zostają do porównania.

Oznaczenia: **[O]** policzone drugą metodą, **[P]** z pracy inżynierskiej, **[K]** z karty katalogowej lub dokumentacji, **[S]** mój szacunek. Nic nie zostało jeszcze zmierzone na gotowej drukarce.

## 1. Wynik
1. **Znalazłem błędy montażowe i je poprawiłem.** FL i FR w poprzedniej wersji nie dawały się włożyć między profile, a wiele śrub M5x12 było za krótkich. Nie drukuj starych plików (rozdział 2).
2. **Rama stołu wystarcza.** Przy wydruku 5 kg narożnik ugina się o ok. 0,03 mm.
3. **Najsłabsza w stole jest płyta grzewcza 3 mm na 4 śrubach.** Sama różnica od ciężaru wydruku 2 kg to 0,2 mm. Do ciężkich wydruków weź płytę 5–6 mm.
4. **Najsłabsze w napędzie są wały silników, a nie wydruki.** Naciąg 32 N daje na tylnym wale 64 N, a karta takiego silnika podaje 21 N. Nie napinaj mocniej.
5. **Silniki mają duży zapas. Przyspieszenie ogranicza oś Y:** 6700 mm/s² z pomiaru w pracy. Zostań przy 5000–6000 mm/s².
6. **Śruby Tr8 400 mm** dają skok 331 zamiast 287 mm. Trzeba do nich wydrukować tylko 3 inne ramiona i podnieść szyny Z o 14 mm.

## 2. Błędy i zmienione pliki
| Błąd | Poprawka | Pliki |
|---|---|---|
| FL z silnikiem blokował się o górny profil po 6 mm | usunięta wewnętrzna ścianka; część wsuwa się z lewej strony | `parts_v2/FL_mocowanie` |
| FR blokował się o t023 po 6 mm | wycięcie w płycie; silnik wsuwa się osobno od środka | `parts_v2/FR_mocowanie` |
| FR: 8,5 MPa w poprzek warstw w narożu płyty | żebro na całej szerokości, teraz 3,8 MPa | `parts_v2/FR_mocowanie` |
| t022 nie dawał się włożyć przy zamontowanym FL i uginał się o 0,23 mm | bez bocznej ścianki, usztywnione widełki: 0,13 mm; otwór pod śrubę z łbem kulistym | `parts_v2/t022_blok` |
| Górne łożyska Z pasowały tylko do śrub 350 mm | przesuwają się w rowku słupka, pasują do 350 i 400 mm | `os_Z/Z_lozysko_lewe`, `_prawe`, `_tyl` |
| Tylne ramię: brak dostępu klucza do klocka nakrętki | tunel klucza przez całą ściankę | `os_Z/Z_ramie_tyl` |
| Śruby M5 za krótkie albo sięgające dna rowka | nowa tabela w rozdziale 5 | listy śrub |

**Jeśli masz pobrane starsze wersje tych plików, skasuj je u siebie i ich nie drukuj.** Pozostałe części mają tę samą geometrię.

Po poprawkach: 0 kolizji w symulacji ruchu XY i Z, 0 błędów plików STL i 3MF.

## 3. Stół i oś Z
### Masa
| Element | kg | Skąd |
|---|---|---|
| Płyta aluminiowa 310×310×3 | 0,78 | model [O] |
| Rama 2020 | 0,55 | model [O] |
| Grzałka, mata, blacha PEI | 0,91 | [S] |
| Narożniki, kule, śruby | 0,20 | [S] |
| **Razem na kulach** | **2,4** | |
| Ramiona, wózki, nakrętki | 0,84 | [O] i [S] |
| **Razem na śrubach Tr8** | **3,3** | |

Przy wydruku 5 kg na środku kule niosą 18 / 18 / 37 N, najwięcej tylna.

### Ugięcia statyczne
| Co | Rachunek ręczny | CalculiX |
|---|---|---|
| Narożnik ramy stołu, 0 / 2 / 5 kg | 0,007 / 0,017 / 0,032 mm | 0,008 / 0,016 / 0,029 mm |
| Płyta 3 mm, sam ciężar | 0,08 mm | 0,10 mm |

| Płyta na 4 śrubach (różnica wysokości) | sam ciężar | wydruk 2 kg | wydruk 5 kg |
|---|---|---|---|
| **3 mm** | 0,10 mm | 0,28 mm | 0,56 mm |
| 5 mm | 0,03 mm | 0,07 mm | 0,13 mm |
| 8 mm | 0,01 mm | 0,02 mm | 0,03 mm |

Ciężar własny wyrówna siatka stołu, ciężaru rosnącego wydruku już nie. Pusta płyta 0,10 mm mieści się w zmierzonych w pracy 0,196 mm.

**Sprężyny** ugną się dodatkowo o ok. 0,25–0,9 mm przy 2–5 kg [S]. Do ciężkich wydruków zastąp je sztywnymi tulejkami aluminiowymi M3, ok. 13,8 mm. Długość zmierz u siebie.

### Ramiona z ASA
Wózek prowadzi, nakrętka niesie. Przód 21 N, tył 39 N (stół z wydrukiem 5 kg).

| Ramię | 23 °C | 60 °C | 80 °C | 90 °C | po pełzaniu w 60 °C | Największe naprężenie |
|---|---|---|---|---|---|---|
| przód | 0,026 | 0,034 | 0,051 | 0,085 | 0,10 mm | 2,7 MPa |
| tył | 0,035 | 0,047 | 0,070 | 0,117 | 0,14 mm | 3,5 MPa |
| przód 400 | 0,025 | 0,033 | 0,049 | 0,082 | 0,10 mm | 1,9 MPa |
| tył 400 | 0,036 | 0,048 | 0,073 | 0,121 | 0,15 mm | 3,8 MPa |

- Moduł: 2000 MPa na zimno. Karty podają 1600–2400 MPa zależnie od producenta [K]. Dla 60 / 80 / 90 °C przyjąłem 1500 / 1000 / 600 MPa, a pełzanie jako 1/3 modułu [S].
- Temperatura ugięcia ASA to 86–100 °C [K]. Przy komorze 50–60 °C jest zapas. Ramię nie może dotykać gorącej płyty.
- Tylne ramię przekracza próg 2–3 MPa, przy którym liczę się z pełzaniem. Ramiona drukuj ze 100% wypełnieniem i rób `Z_TILT_ADJUST` przed każdym wydrukiem. Jeśli korekta tyłu z tygodnia na tydzień rośnie, zrób to ramię z aluminium.

### Pozostałe
| Element | Wynik | Ocena |
|---|---|---|
| Magnes, szczelina 1,5 mm | ok. 1,8 N na kulę [S] | pomaga, ale stół trzyma głównie ciężar |
| Wydruk 2 kg w samym tylnym rogu | stół zaczyna się przechylać od ok. 1,7 kg | ciężkie wydruki stawiaj na środku |
| Kule przy szarpaniu ramy | tracą styk przy 3,2–4,8 m/s² ramy | odpowiada to ok. 8000 mm/s² przy bramie 2,5 kg [S] |
| Wyboczenie Tr8 350 / 400 mm | 1119 / 629 N wobec 39 N | zapas 28 / 16 razy |
| Wózek MGN15H | 1,2 Nm wobec 57,8 Nm [K] | zapas 46 razy |
| Łożysko 608 | górny koniec tylko prowadzi, prawie bez siły | wystarcza |
| Opadanie stołu bez prądu | 0,008–0,035 Nm na silnik; samo trzymanie podobnego silnika 0,025 Nm [K] | **z ciężkim wydrukiem stół może opaść po `M84` lub zaniku prądu** |

**Sprzęgło elastyczne nie może nieść stołu.** Koniec śruby Tr8 ma stać wprost na wale silnika, wewnątrz sprzęgła. Dopiero wtedy dokręć wkręty. Siła trafia na łożysko silnika: do 39 N z tyłu, a podobne silniki mają w kartach 10–15 N [K]. Przy małych obrotach to ryzyko przyspieszonego zużycia, nie nagłej awarii. Gdy silnik Z zacznie zgrzytać lub złapie luz osiowy, trzeba dodać łożysko oporowe pod śrubą.

## 4. Napęd XY
### Siły
| Przyspieszenie | Brama 1,0 kg: siła / opóźnienie | Brama 2,5 kg: siła / opóźnienie |
|---|---|---|
| 3000 | 3 N / 0,03 mm | 7,5 N / 0,08 mm |
| 6000 | 6 N / 0,06 mm | 15 N / 0,15 mm |
| 10 000 | 10 N / 0,10 mm | 25 N / 0,26 mm |
| 20 000 | 20 N / 0,20 mm | 50 N / 0,51 mm |

- Największe przypadki zużywają 24% momentu silników (**sprostowanie:** z bezwładnością wirników 33%). Pasek nie luzuje się nawet przy 20 000 mm/s².
- **Pasek:** z rezonansu 74,4 Hz wychodzi EA ok. 12 kN, a Gates podaje 25 kN dla swojego paska 9 mm. Połowa podatności siedzi więc w tańszym pasku albo w starych mocowaniach.

### Naciąg i wały
| Miejsce | Siła przy 32 N | Karta silnika [K] |
|---|---|---|
| wały RL i RR | 64 N | 21 N na 20 mm wału; podobne silniki 28 N |
| wały FL i FR | 45 N | jak wyżej |

- Naprężenie wału 83 MPa i trwałość łożysk rzędu 36 000 h [S] nie wskazują na szybkie uszkodzenie, ale **wartość z karty jest przekroczona ok. 3 razy z tyłu i 2 razy z przodu**. Drukarki tego typu pracują tak często, lecz to nie jest zapas.
- Praca przyjmuje masę paska 0,015 kg/m. Z danych Gates wychodzi ok. 0,010 kg/m. Wtedy 45 Hz na przednim odcinku oznacza **ok. 21 N, a nie 32 N**. Zważ metr paska, żeby to rozstrzygnąć. Do tego czasu trzymaj 45 Hz i nie przekraczaj 50 Hz.
- Gates zaleca do pozycjonowania 113–151 N na odcinek. Dla wału 5 mm to za dużo, więc tego nie stosuj.

### Mocowania, 40 N na odcinek
Etap 5 zakładał przyklejenie do profilu. Teraz część trzyma się tylko pod podkładkami śrub, siatka jest gęstsza, a szpary przy słupkach wypełniają podkładki.

| Część | Etap 5 | Teraz | W 60 °C | Naprężenie w poprzek warstw | Zapas do 11 MPa |
|---|---|---|---|---|---|
| RL, RR | 0,023 | 0,022 | 0,030 mm | 0,9 MPa | 12 |
| FL | 0,015 | 0,050 | 0,067 mm | 3,4 MPa | 3,2 |
| **FR** | 0,072 | 0,110 | 0,146 mm | **3,8 MPa** | **2,9** |
| **t022** | 0,147 | **0,130** | 0,174 mm | 1,5 MPa | 7 |
| t023 | 0,169 | 0,032 | 0,043 mm | 0,7 MPa | 16 |

- 11 MPa to spójność warstw z karty Prusament. Polymaker podaje 32 MPa w osi Z, więc liczę ostrożnie. Zapas dotyczy krótkiego obciążenia.
- **t023 jest sztywny tylko z podkładkami w szparze przy słupku.** Bez nich trzyma go sam profil Y i wraca wynik 0,169 mm.
- t022 ma w litym materiale 5,4 MPa, więc może pełznąć. **Jeśli chcesz zrobić coś z aluminium, zacznij od t022, potem FR.** Praca też zaleca aluminium (s. 42).

### Śruby, belka, wózki
| Element | Wynik | Zapas |
|---|---|---|
| Sanie, świeżo dokręcone | tarcie 400 N wobec 78 N | 5 |
| Sanie, śruby osłabione przez pełzanie ASA do 150 N [S] | 120 N wobec 78 N | 1,5 |
| t022, t023 na nakrętkach T | 300 N wobec 55 N | 5,5 |
| Belka karbonowa 20×20×1 pod głowicą | 0,03 mm (0,02–0,04) | |
| Belka przy 20 000 mm/s² | 0,06 mm, 2 MPa | duży |

Belka: moduł 50–120 GPa i ścianka 1 mm to założenia. Śruba napinająca M5 trzyma sanie dodatkowo, nawet gdy tarcie spadnie. **Śruby sań dociągnij po pierwszej dobie i po pierwszym nagrzaniu komory.**

**Rolki:** Gates zaleca gładką rolkę pod zębami paska o średnicy min. 25,4 mm, a zębatą od 12 zębów. Rolki t022 i t023 są mniejsze. Jeśli zobaczysz na wydruku falę co 2 mm, zamień je na zębate 20T.

## 5. Montaż
Każdą śrubę sprawdziłem na siatkach złożenia: grubość materiału, ile wystaje w rowek, czy wejdzie łeb i klucz. Wsuwanie części sprawdziłem krokami co 3 mm.

**Głębokość rowka:** model ma 6,55 mm, a strona sprzedawcy profilu z pracy [16] 5,5 mm. Dobrałem śruby tak, by wystawały 4,5–5,2 mm, więc pasują do obu.

| Miejsce | Śruba | Podkładki | Szt. |
|---|---|---|---|
| RL, RR do profilu i słupka | M5x14 | 2 | 16 |
| FL do profilu Y i słupka | M5x16 | 2 | 4 |
| FL do profilu przedniego (+ 1 mm podkładek pod stopką) | M5x14 | 1 | 2 |
| FR z zewnątrz | M5x14 | 2 | 3 |
| FR od środka | M5x20 (dawniej M5x18 i 2 podkładki) | 2 | 4 |
| t022 z góry | M5x14 | 1 | 2 |
| t022 do słupka | **M5x16 z łbem kulistym (ISO 7380)** | 1 | 1 |
| t023 do słupka / do profilu Y | M5x12 / M5x14 | 1 / 2 | 2 / 1 |
| Silniki Z | M5x14 | 2 | 16 |
| Górne łożyska Z | M5x14 | 2 (tylne) lub 1 (przednie) | 6 |
| Uchwyt krańcówek | M5x14 | 2 | 2 |
| Kule, narożniki stołu, prowadnica wiązki | M5x12 | 1 | 16 |
| Klocki nakrętek Tr8 | **M5x30** | 1 przód, 2 tył | 6 |
| Ramiona do wózków Z | M3x10 | 2 | 12 |

Otwór w wózku MGN15H to M3 o głębokości 4 mm [K]. Dłuższa śruba uszkodzi wózek. Nakrętki T muszą być **obrotowe lub wkładane z góry**, bo rama jest już skręcona.

### Kolejność z przodu
1. **FL z silnikiem i kołem:** przyłóż z lewej strony, 33 mm za miejscem docelowym, i przesuń do przodu.
2. **t022 z rolką i osią:** wsuń od środka. Śruba do słupka ma imbus 3 mm, wejdzie krótkim końcem klucza.
3. **FR bez silnika:** wsuń z prawej strony 30 mm wyżej i opuść.
4. **t023 z rolką i osią:** wsuń od środka.
5. **Silnik FR z kołem:** wsuń od środka przez wycięcie, M3 dokręć od dołu.

Osie rolek skręć na stole, bo po montażu nie ma do nich dostępu. Z tyłu najpierw przykręć wsporniki, potem wsuń sanie z gotowym silnikiem od przodu.

**Wymiana paska:** pasek ma wolne końce przy karetce X, więc przeciągniesz go bez zdejmowania mocowań. Oceniłem to z układu części, nie symulacją. **Wymiana silnika FL** wymaga wyjęcia t022.

### Kierunek druku
| Część | Warstwy | Główne obciążenie |
|---|---|---|
| sanie, FL, FR | poziomo | wzdłuż warstw; w ściankach zginanie w poprzek, dlatego FR dostał żebro |
| wsporniki RL, RR, t022, t023 | pionowo, równolegle do profilu Y | głównie wzdłuż warstw |
| ramiona Z | poziomo | w poprzek warstw najwyżej 2,2 MPa, zapas 5 |

**Druk według pracy (s. 30 i 42):** warstwa 0,2, pierwsza 0,15 mm, 6 obrysów, 7 warstw góra i dół, żyroid min. 60%, uchwyty gantry 70%. Ode mnie: 100% dla FR, t022, t023 i ramion Z.

## 6. Śruby Tr8 dłuższe: 400 mm
| | 350 mm | 400 mm |
|---|---|---|
| Skok z modelu | 287,5 mm | 330,6 mm |
| Skok bez podnoszenia szyn Z | 287,5 mm | ok. 317 mm |
| `position_max` po sprawdzeniu ręką | 286 | 329 |
| Ramiona | `os_Z` | **`os_Z_400`** |
| Pozostałe części | wspólne | wspólne |

- Szyny Z podnieś o 14 mm: przód 59,5–459,5 mm, tył 63–463 mm od dołu ramy.
- Potem ogranicza długość szyn. Dłuższa szyna dałaby tylko ok. 7 mm, więc nie warto. Śruba 450 mm uderzy w napęd XY.
- Obroty krytyczne ok. 4580/min, a przy 15 mm/s śruba robi 112/min.
- Praca (s. 61) szacuje 330 mm, ale z przeniesieniem napędu XY i dłuższym profilem nr 5. W wersji 2 nie jest to potrzebne.
- **Wybierz długość przed drukiem ramion.** Śruby musisz mieć trzy, wszystkie takie same.

## 7. Jakość przy dużej prędkości
### Input shaper
Liczone wzorami Klippera, wygładzenie najwyżej 0,12 mm. Kontrola: odtwarzam wszystkie limity z rys. 97 i 98 z dokładnością do 1,5%, np. MZV 74,4 Hz: praca 16 300, rachunek 16 307.

| Rezonans | ZV | MZV | EI |
|---|---|---|---|
| 24 Hz (bujanie ramy) | 1900 | 1600 | 900 |
| 47,6 Hz (Y z pracy) | | **6700** | |
| 50 Hz | 9700 | 7400 | 4600 |
| 55 Hz | 11 800 | 8900 | 5500 |
| 74,4 Hz (X z pracy) | 21 600 | 16 300 | 10 100 |

- **Bez shapera** drganie nie przekracza 0,05 mm do ok. 4900 mm/s² przy 50 Hz i 10 900 mm/s² przy 74 Hz.
- **Zalecam MZV w obu osiach.** W pracy Klipper wybrał dla Y 2HUMP_EI, ale MZV 47,6 Hz ma ten sam limit 6700 i podobne drgania (0,7% wobec 0,5%).
- `max_accel` jest wspólny dla obu osi, więc rządzi Y: 5000–6000 mm/s².
- **Bujanie ramy:** na rys. 98 dominują 47 i 66 Hz, a przy ok. 12 Hz jest tylko mały pik. Moje 16–24 Hz z etapu 5 jest więc słabo wzbudzane, albo rama jest sztywniejsza, niż założyłem. Najpierw zmierz, potem decyduj o skośnych płaskownikach.

### Startowe wartości
| Ustawienie | Wartość | Uwagi |
|---|---|---|
| `max_accel` | 3000, po shaperze 5000–6000 | ściana zewnętrzna 2000–3000 |
| `square_corner_velocity` | 5 | Klipper zaleca 5 razem z shaperem |
| `run_current` XY | 1,1 A, najwyżej 1,2 A | potrzeba mniej niż 1/4 momentu |
| `stealthchop_threshold` XY | 0 (spreadCycle) | jak dotąd |
| Chopper TMC5160 | domyślne Klippera: TBL 2, TOFF 3, HSTRT 5, HEND 2 | zmieniaj tylko, gdy silniki piszczą |
| `microsteps` XY | 16 z `interpolate: True` | 32 też działa, przy 500 mm/s to 80 tys. kroków/s na silnik; płyta zrobi miliony |
| `pressure_advance` | szukaj 0,02–0,08 | |
| `pressure_advance_smooth_time` | 0,040 (domyślne) | |
| Przepływ ASA | start 20–24 mm³/s | praca podaje 30–35, zmierz |

**Sprawdź moduły TMC5160.** Praca podaje wersję EZ. BTT dopuszcza dla niej najwyżej 48 V i **wymaga chłodzenia powyżej 36 V**. Pracujesz więc na granicy i wentylator na sterownikach jest konieczny.

### Strojenie krok po kroku
Polecenia Klippera wpisuj w konsoli Mainsail, a zaczynające się od `~/` w terminalu Raspberry Pi. Trzymaj rękę na wyłączniku.

**1. Paski i synchronizacja silników.** Napnij obie pętle do 45 Hz na przednim odcinku, przy wyłączonych silnikach. Dwa silniki na jednym pasku mogą się po włączeniu lekko naprężać. VzBot radzi poluzować wkręty tylnych kół, napiąć pasek, włączyć silniki i dopiero dokręcić wkręty. U Ciebie piasta może się chować w płycie. Jeśli dostaniesz się kluczem, zrób to po każdym napinaniu.

**2. Porównanie pasków** (wykresy obu pętli mają się pokrywać):
```
TEST_RESONANCES AXIS=1,1 OUTPUT=raw_data
TEST_RESONANCES AXIS=1,-1 OUTPUT=raw_data
~/klipper/scripts/graph_accelerometer.py -c /tmp/raw_data_axis*.csv -o /tmp/paski.png
```
**3. Input shaper**, stół ciepły, głowica na środku:
```
TEST_RESONANCES AXIS=X
TEST_RESONANCES AXIS=Y
~/klipper/scripts/calibrate_shaper.py /tmp/resonances_x_*.csv -o /tmp/x.png --square_corner_velocity=5
~/klipper/scripts/calibrate_shaper.py /tmp/resonances_y_*.csv -o /tmp/y.png --square_corner_velocity=5
```
Wpisz wybrane wartości do `[input_shaper]` albo użyj `SHAPER_CALIBRATE` i `SAVE_CONFIG`. Ustaw `max_accel` według mniejszego wyniku.

**4. Rama.** Przełóż ADXL na górny profil i powtórz test Y. Wyraźny pik poniżej 30 Hz oznacza, że warto dać płaskowniki.

**5. Maksymalny przepływ.** Dysza w powietrzu, temperatura druku. Zaznacz filament, wytłocz 100 mm i zmierz ubytek. 1 mm/s filamentu to 2,4 mm³/s, więc F500 = 20, F600 = 24, F750 = 30 mm³/s:
```
M83
G1 E100 F500
```
Zwiększaj F, aż zabraknie ponad 3% albo ekstruder zacznie przeskakiwać. W slicerze wpisz 80% tej wartości.

**6. Pressure advance**, po przepływie, na wieży z ostrymi rogami:
```
SET_VELOCITY_LIMIT SQUARE_CORNER_VELOCITY=1 ACCEL=500
TUNING_TOWER COMMAND=SET_PRESSURE_ADVANCE PARAMETER=ADVANCE START=0 FACTOR=.005
```
PA = wysokość najlepszych rogów w mm × 0,005. Potem przywróć limity (`RESTART`).

**7. Przyspieszenie na wydruku.** Wieża z dzwonieniem, shaper włączony:
```
TUNING_TOWER COMMAND=SET_VELOCITY_LIMIT PARAMETER=ACCEL START=1500 STEP_DELTA=500 STEP_HEIGHT=5
```
**8. Gubienie kroków.** `G28`, potem `GET_POSITION` i zapisz wartości `mcu`. Wykonaj 5 minut ruchów po przekątnych z rosnącą prędkością, znów `G28` i `GET_POSITION`. Różnica ponad 16 mikrokroków to zgubiony pełny krok. Zostaw 30% zapasu.

**9. Duże wydruki.** Nagrzej stół 15–20 min, potem `G28`, `Z_TILT_ADJUST`, `G28 Z`, `BED_MESH_CALIBRATE`.

**10. Skos.** Wydrukuj kwadrat min. 200 mm, zmierz przekątne AC, BD i bok AD (przykładowe liczby zamień na swoje):
```
SET_SKEW XY=282.9,282.7,200.0
SKEW_PROFILE SAVE=skos
SAVE_CONFIG
```
W starcie wydruku dodaj `SKEW_PROFILE LOAD=skos`. Najpierw popraw ramę przyrządami, programem tylko resztę.

## 8. Dane z pracy
Źródło: pełna wersja z repozytorium (125 stron). Plik PDF w folderze na dysku to starszy szkic, 67 stron, bez rozdziałów 5 i 6. Numery stron z pełnej wersji.

| Dana | Wartość | Miejsce |
|---|---|---|
| Rama | 620 ×4, 490 ×12, 500 ×1 mm | rys. 14, s. 14–15 |
| Profil 2020 | Ix 6531 mm⁴, 0,429 kg/m, E 69 GPa | tab. 1, s. 15 |
| Ugięcie profilu, 10 N, 490 mm | 0,0544 i 0,0136 mm; sprawdziłem, zgodne | s. 16 |
| MES ramy | Y 33,4, X 35,6 Hz | tab. 2, s. 21 |
| Pasek | 9 mm, 0,015 kg/m, 25–40 N, 45–55 Hz na 0,46 m | s. 30–33 |
| Koło, silnik | 20T; 0,59 Nm, 2 A, 3 mH, 1,6 Ω, 48 mm, wał 5×24, 390 g | s. 35, rys. 78 s. 73 |
| Średnica z paskiem | zębate 13,9, gładkie 14,9 mm | s. 36 |
| Hotend | 30–35 mm³/s | s. 49 |
| Oś Z | Tr8x8 350 mm, 350−14−36−12−8 = 280 mm | s. 56, 61 |
| Stół | rama 260 i 300 mm, płaskownik 20×260×5, sprężyny | s. 63–65 |
| Przyspieszenie teoretyczne | 44,25 m/s² przy 2 kg | s. 74–75 |
| Zasilanie | 24 V 600 W, 48 V 250 W, stół 300 W | tab. 3, s. 77 |
| Z_TILT, siatka stołu | 0,0075 mm; 0,196 mm przy 60 °C | s. 108, rys. 96 s. 109 |
| Shaper X | MZV 74,4 Hz, 16 300 mm/s², 0,45 kg | rys. 97, s. 111 |
| Shaper Y | 2HUMP_EI 79,4 Hz, 6700 mm/s², 2,5 kg | rys. 98, s. 112 |

Dane z pracy nie zmieniły wymiarów z wcześniejszych etapów. Zmieniły parametry druku, głębokość rowka (przez źródło 16), ocenę naciągu i startowe PA.

## 9. Gdzie wersja 2 odbiega od pracy
| Praca | Wersja 2 | Dlaczego |
|---|---|---|
| Szyny Y z boku, profile Y wyżej | szyny na górze, profile niżej o 18,5 mm | Twoja decyzja, więcej miejsca w Z |
| Belka X z profilu 2020 z MGN15 | belka karbonowa z MGN9H | taka jest w nowym modelu i u Ciebie |
| Rozstaw kół 437 / 429 / 441 i 410 / 442 mm (rys. 36) | 518 z tyłu, 491 i 527 z przodu; 436 i 415 mm wzdłuż Y | nowe gantry i szyny na profilach |
| Naciąg przesuwem silnika w gnieździe | sanie ze śrubą napinającą | regulacja i pewna blokada |
| Śruby Tr8 wolne u góry | łożysko 608 u góry | śruba prowadzona z obu stron |
| Stół na płaskowniku, 3 punkty | rama na 3 kulach w rowkach V | rozszerza się bez naprężeń |
| KlickyNG | BLTouch | Twoja decyzja. Praca (s. 85) odrzuciła go z powodu masy; limit i tak wyznacza Y |
| Bazowanie bez krańcówek | miejsca na krańcówki X i Y | Twoja prośba |
| `max_accel` 20 000 | 5000–6000 | pomiar Y z samej pracy: 6700 |

## 10. Sprzeczności do wyjaśnienia
| Sprzeczność | Co przyjąłem |
|---|---|
| Masa bramy: 2 kg (s. 74, 113) i 2,5 kg (s. 112). Z rezonansu 47,6 Hz i sztywności paska z osi X wychodzi ok. 1,1 kg | liczę dla obu, **zważ bramę** |
| Rezonans Y 50–55 Hz w tekście, na rys. 98 pik przy ok. 47 Hz | 47,6 Hz |
| PA „typowo 0,02–0,04” (s. 98), wieża z 0,5 (s. 117) | 0,02–0,08. 0,5 to ok. 10 razy za dużo dla direct drive |
| Test przy 18 000 mm/s² (s. 115), limit Y 6700 (s. 112) | 6700 |
| Prąd 1,2 A w pracy, 1,1 A w `printer.cfg` | 1,1 A |
| 1,2 A „85% prądu znamionowego” (s. 95): zgadza się dla wartości szczytowej 1,7 A, skutecznie to 60% | silniki mają zapas prądu |
| Mikrokroki 32 w pracy, 16 w `printer.cfg` | 16 |
| Z: 280 mm (s. 61), 270 w konfiguracji (s. 94) | 287,5 z modelu, do sprawdzenia ręką |
| Siatka stołu 0,405 i 0,196 mm na tej samej stronie (s. 110) | 0,196, zgodne z rys. 96 |
| Grzałka stołu 300 W (s. 77) i 220 W (s. 110) | bez wpływu, sprawdź przed doborem płyty 5–6 mm |
| Promień koła 6 mm (s. 74) | 6,37 mm z 20 zębów po 2 mm; wynik pracy spada do 41,7 m/s² |
| Bazowanie „prawy tylny róg X=321”, w kodzie `position_endstop: 0` (s. 93–94) | X w lewo, jak w `printer.cfg` |
| Ramię stołu: rozstaw 34×25 mm (rys. 66), tylne wygląda na 25×25 | MGN15H 25×25, **zmierz wózki Z przed drukiem ramion** |
| Podczas testu X drga głównie oś Y czujnika i odwrotnie (rys. 97, 98) | ADXL jest obrócony o 90°; Klipper sumuje osie, wynik jest dobry, warto poprawić `axes_map` |

## 11. Źródła
Dostęp 26.12.2026. Numery według bibliografii pracy.

| Nr | Adres | Co z niego pochodzi |
|---|---|---|
| 10 | docs.vzbot.org | synchronizacja dwóch silników, `STEPPER_BUZZ`; naciąg 135–180 Hz na odcinku 150 mm dla wersji drukowanej. Zaleceń shapera brak |
| 11 | drmrehorst.blogspot.com, „CoreXY mechanism layout” | odcinki o zmiennej długości muszą być równoległe do szyn; pasek mierzyć na kole |
| 12 | 3ddistributed.com, CoreXY kinematics | tylko opis; tekst i tabela przeczą sobie co do kierunków, nie użyłem |
| 13 | en.wikipedia.org/wiki/String_vibration | wzór na częstotliwość paska |
| 14 | gates.com/us/en.html | **strona odmówiła dostępu (403)**. Zastępczo: podręcznik Gates „Light Power & Precision” (maxiparts.com.au): EA ok. 25,4 kN, naciąg, średnice rolek. Masa paska ok. 0,010 kg/m wyliczona ze współczynnika, nie podana wprost |
| 16 | aluxprofile.pl, 2020 V-slot | Ix 6531 mm⁴, 0,429 kg/m, rowek 5,5 mm |
| 17, 41 | GitHub: Dragon Burner, Sherpa Mini | brak masy, prądu i PA |
| 19 | phaetus.com/products/dragon-hotend-hf | **strona nie istnieje (404)**. 30–35 mm³/s tylko za pracą |
| 21 | kwapil.at, Technical Manual | wyższe napięcie utrzymuje moment przy większych obrotach. Porównania 24/48/60 V nie znalazłem w tekście |
| 23 | linearmotiontips.com | moment napędu pasowego |
| 29, 31, 50 | klipper3d.org i repozytorium Klipper | polecenia, wzory shaperów, wartości domyślne, PA |
| 45 | github.com/bigtreetech/Octopus-Max-EZ, konfiguracja Klippera | BLTouch: PB14 sterowanie, PB15 sygnał |

**Dodane przeze mnie:**
| Karta | Co z niej pochodzi |
|---|---|
| HIWIN MG, 2025 (motionusa.com) i 2023 (damencnc.com) | MGN15H: 6,37 / 9,11 kN, 57,8 Nm, gwint M3×4 |
| SKF, łożysko 608 | 3,45 / 1,37 kN |
| 17HS19-2004S1 (maritex.eu) | te same parametry co w pracy; „LENGTH 20mm: 21N MAX”, odczytuję to jako siłę promieniową |
| Oriental Motor PKP246 i seria 42 mm (chipdip.ru) | osiowo ok. 10 N, promieniowo 28 N na 20 mm |
| BTT EZ5160 Pro (bttwiki.com) | 8–48 V, 2,5 A, chłodzenie powyżej 36 V |
| Prusament ASA, 2024 | moduł 1,6–1,7 GPa, spójność warstw 11 MPa, HDT 86 / 93 °C |
| Polymaker PolyLite ASA | moduł 2,38 / 1,97 GPa, w Z 32 MPa, HDT 100 °C |

Siatki, wzory i wyniki: skrypty `dc_*.py`.

## 12. Czego to nie rozstrzyga
- Prawdziwej sztywności kątowników, wydruków i sprężyn oraz pełzania Twojego ASA w cieple.
- Masy bramy, masy paska i grubości belki.
- Przewodów i dokładnej bryły BLTouch.
