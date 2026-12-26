# Etap 7: śruby Tr8 400 mm i nowe limity przyspieszeń

**[O]** obliczone, **[J]** podane przez Jakuba, **[K]** z karty, **[S]** szacunek. Na nowej konstrukcji nic nie jest jeszcze zmierzone.

## 1. Śruby 400 mm
Złożenie i symulacja używają teraz domyślnie ramion `os_Z_400` i szyn Z wyższych o 14 mm.

| | Wynik |
|---|---|
| Skok od stołu pod dyszą w dół | **330,6 mm** z modelu |
| `position_max` | **320**, po sprawdzeniu ręką do 325 |
| Kolizje w ruchu X/Y (288 położeń) | 0 |
| Kolizje w ruchu Z (19 położeń) | 0 |
| Stół u góry, gantry w skrajnych położeniach, BLTouch po prawej | 0 |

**Znaleziony błąd:** wózek Z mijał górne łożysko tylko o 0,5 mm (z przodu) i 1,2 mm (z tyłu). Przy śrubach 350 mm łożyska były niżej, a poprzednia kontrola osi Z tej pary nie wykazała. Podciąłem `Z_lozysko_lewe`, `_prawe` i `_tyl`. **Poprzednich wersji tych trzech części nie drukuj.**

| Najmniejsze luzy w osi Z | mm |
|---|---|
| wózek Z – górne łożysko, przód / tył | 2,15 / 2,4 |
| tylne ramię – tylne łożysko | 2,2 |
| przednie ramiona – łożyska | 2,4 |
| prawy wózek Z – t023 | 2,7 |
| ramiona i nakrętki – sprzęgła, stół na dole | 3,1 |

W osi X/Y najciaśniej jest przy bazowaniu: 1,1 mm między głowicą a uchwytem krańcówek.

Górny koniec wózków wypada równo z końcem szyn, gdy stół jest 1,5 mm nad dyszą. Nie wpychaj stołu wyżej ręką, bo wózek zacznie schodzić z szyny.

**Szyny Z:** klocek `przyrzady/wzorzec_szyn_Z_400` ustawia wysokość: 39,5 mm nad dolnym profilem z przodu, 63 mm nad blatem z tyłu. W modelu mieści się we wszystkich trzech miejscach, dopóki nie ma mocowań silników Z.

## 2. Co mówi wynik 55 000 (X) i 24 000 (Y) mm/s²
Dane [J], po lepszym napięciu pasków w starej konstrukcji. W pracy było 16 300 i 6700. Typu filtra ani częstotliwości jeszcze nie znam.

**Czym jest ta liczba:** to przyspieszenie, przy którym filtr zaokrągla szczegóły o ok. 0,12 mm. **Nie mówi, czy silniki zgubią kroki, czy części wytrzymają.** Limit rośnie z kwadratem częstotliwości.

| Filtr | X: częstotliwość | X: sztywność przy 0,45 kg | Y: częstotliwość | Y: sztywność przy 1,0 / 2,5 kg |
|---|---|---|---|---|
| ZV | 119 Hz | 250 N/mm | 78 Hz | 243 / 607 N/mm |
| MZV | 137 Hz | 332 N/mm | 90 Hz | 322 / 804 N/mm |
| EI | 174 Hz | odpada | 115 Hz | 520 / 1300 N/mm |
| 2HUMP_EI | 227 Hz | odpada | 150 Hz | na granicy |

- Klipper nie proponuje filtrów powyżej 150 Hz, więc dla X zostaje **ZV albo MZV**. Częstotliwość filtra nie musi być dokładnie rezonansem, szczególnie dla EI i 2HUMP_EI.
- **Brama waży raczej ok. 1 kg niż 2,5 kg.** Jeśli obie osie mają ten sam filtr i tę samą sztywność, stosunek limitów daje 1,03 kg. Stary pomiar daje 1,10 kg. Waga to potwierdzi.
- **Sam naciąg tego nie tłumaczy.** Układ musiałby być 2,5–3,4 razy sztywniejszy niż wtedy (98 N/mm). Napięcie paska zmienia jego sztywność niewiele, dopóki żaden odcinek się nie luzuje.
- Najpewniej wcześniej pasek się luzował albo ruszało się mocowanie lub rolka. Mocniejszy naciąg skasował ten luz.
- Wynik X jest podejrzanie wysoki. Oryginalny pasek Gates 9 mm na idealnie sztywnych mocowaniach dałby ok. 206 N/mm, czyli 34 000 (MZV) lub 45 000 (ZV). Typowy test kończy się przy ok. 135 Hz, więc szczyt mógł wypaść na skraju wykresu. Potrzebny jest wykres albo plik CSV.

## 3. Obciążenia przy dużych przyspieszeniach
Ruch w Y, naciąg 32 N na odcinek, moment dostępny 0,325 Nm przy 1,1 A (do ok. 900 mm/s przy 48 V).

| Brama | mm/s² | Siła | Zmiana naciągu | Najluźniejszy odcinek | Moment | Wał z tyłu | t022 | FR |
|---|---|---|---|---|---|---|---|---|
| 1,0 kg | 10 000 | 10 N | 2,5 N | 30 (27) N | 11% | 69 N | 0,11 mm | 0,10 mm |
| 1,0 kg | 15 000 | 15 N | 3,8 N | 28 (24) N | 17% | 72 N | 0,12 mm | 0,10 mm |
| 1,0 kg | 20 000 | 20 N | 5 N | 27 (22) N | 23% | 74 N | 0,12 mm | 0,10 mm |
| 1,0 kg | 24 000 | 24 N | 6 N | 26 (20) N | 27% | 76 N | 0,12 mm | 0,10 mm |
| 2,5 kg | 10 000 | 25 N | 6,3 N | 26 (20) N | 17% | 76 N | 0,12 mm | 0,11 mm |
| 2,5 kg | 15 000 | 38 N | 9,4 N | 23 (13) N | 25% | 83 N | 0,13 mm | 0,11 mm |
| 2,5 kg | 20 000 | 50 N | 12,5 N | 20 (7) N | 33% | 89 N | 0,15 mm | 0,12 mm |
| 2,5 kg | 24 000 | 60 N | 15 N | 17 **(2)** N | 40% | 94 N | 0,15 mm | 0,13 mm |

W nawiasie: gdy silniki dzielą się siłą nierówno i jeden ciągnie prawie sam.

- **Silniki wystarczą** z ok. 60% zapasu, licząc bezwładność wirników. Rezonans silnika i opory mogą ten zapas zmniejszyć.
- **Naprężenia przy 24 000 i 2,5 kg:** t022 6,3 MPa, FR 4,5 MPa. Pęknięcie przy krótkim obciążeniu nie grozi, problemem jest stałe pełzanie od naciągu.
- **Sanie napinacza** nie ślizgają się: zapas 4,3–5,8, a po osłabieniu śrub przez pełzanie [S] 1,3–1,7. Śruba napinająca trzyma dodatkowo.
- **Pierwszy w kolejce jest stół.** Leży na kulach i traci z nimi styk przy sile bramy ok. 20 N [S]. To 20 000 mm/s² przy bramie 1 kg, ale **tylko 8000 przy 2,5 kg**. Drgania ramy obniżają ten próg.

**Uderzenie w zderzak przy błędzie** (sztywność zderzaka 200 N/mm to założenie):
| Prędkość | brama 1,0 kg | brama 2,5 kg |
|---|---|---|
| 50 mm/s | 30 N | 41 N |
| 300 mm/s | 180 N | 244 N |
| 500 mm/s | 300 N | 406 N |

Same silniki dociskają bramę siłą do ok. 200 N. Zderzaki i krańcówki nie są więc hamulcem dla pełnej prędkości. Bazuj przy najwyżej 50 mm/s i zawsze miej ustawione `position_min` i `position_max`.

## 4. Naciąg paska
Przedni odcinek 507 mm. Pierwsza liczba dla masy paska 0,010 kg/m (z danych Gates), druga dla 0,015 (z pracy).

| Częstotliwość | Naciąg | Wał z tyłu | Wał z przodu | Naprężenie wału z tyłu | Łożysko z tyłu, trwałość [S] | t022 |
|---|---|---|---|---|---|---|
| 45 Hz | 21–31 N | 42–62 N | 30–44 N | 55–81 MPa | 39–125 tys. h | 0,07–0,10 mm |
| **50 Hz** | **26–39 N** | 52–77 N | 37–55 N | 68–101 MPa | 21–66 tys. h | 0,09–0,13 mm |
| 55 Hz | 32–47 N | 63–93 N | 45–66 N | 83–122 MPa | 12–37 tys. h | 0,10–0,15 mm |
| 60 Hz | 38–56 N | 76–111 N | 53–79 N | 98–145 MPa | 7–22 tys. h | 0,12–0,18 mm |

**Zmieniam zalecenie: celuj w 50 Hz, dopuszczam do 55 Hz.** Wcześniej pisałem 45 Hz i najwyżej 50.
- Dolną granicę wyznacza luz: nawet przy 24 000 mm/s² i ciężkiej bramie potrzeba co najmniej 30 N.
- Powyżej 55 Hz sztywność już prawie nie rośnie, a rosną obciążenie wału i pełzanie ASA.
- Karta podobnego silnika podaje 21–28 N na wale. Przekraczasz ją w każdym wierszu, więc łożysko silnika traktuj jak część zużywalną. Sprawdzaj luz wału co kilka miesięcy.
- Podnoś naciąg po 2 Hz i po każdym kroku mierz input shaper. Gdy wynik przestaje rosnąć, wróć o krok.

**Drugie podparcie wału:** przy obecnych silnikach się nie zmieści. Wał ma 24 mm, a koło kończy się 22,5 mm od czoła, więc zostaje 1,5 mm. Potrzebne byłyby silniki z wałem co najmniej 30 mm i łożysko 625 w dodatkowej płytce. Nie projektuję tego teraz.

**Tańsza opcja:** aluminiowe t022, potem FR. Usuwa pełzanie, ale nie odciąża wałów.

## 5. Ustawienia
| | Pierwsze uruchomienie | Jakość, po pomiarze | Szybkość, po pomiarze |
|---|---|---|---|
| `max_accel`, brama ok. 1 kg | 3000 | 8000 | 15 000 |
| `max_accel`, brama ok. 2,5 kg | 3000 | 5000 | 8000 |
| Ściana zewnętrzna | 2000 | 3000–5000 | 5000–8000 |
| `max_velocity` | 300 | 300 | 500 |
| `square_corner_velocity` | 5 | 5 | 8 |
| `minimum_cruise_ratio` | 0,5 | 0,5 | 0,25 |

- **Po przebudowie zmierz rezonanse od nowa.** 55 000 i 24 000 dotyczą starej konstrukcji.
- `max_accel` nie może przekroczyć 80% niższego z dwóch zmierzonych limitów. `max_accel` jest wspólny, więc 55 000 w X nie da się wykorzystać osobno.
- 15 000 zostaw dopiero po teście gubienia kroków (etap 6, rozdział 7, krok 8) i obserwacji, czy stół nie podskakuje na kulach.

**Wyższe przyspieszenie szybko przestaje się opłacać.** Przy 24 mm³/s i ścieżce 0,45×0,2 hotend pozwala na 267 mm/s. Odcinek 40 mm trwa wtedy:

| mm/s² | 5000 | 8000 | 10 000 | 15 000 | 24 000 |
|---|---|---|---|---|---|
| s | 0,203 | 0,183 | 0,177 | 0,168 | 0,161 |

Dalej ogranicza przepływ hotendu, a na małych warstwach chłodzenie.

## 6. Czego brakuje
1. Wykres albo plik CSV z nowego pomiaru input shapera, z typem filtra i częstotliwością.
2. Waga bramy z głowicą.
3. Waga jednego metra paska.

Skrypty: `dc_nowe.py`, `wzorzec_szyn.py`, `symulacja.py`.
