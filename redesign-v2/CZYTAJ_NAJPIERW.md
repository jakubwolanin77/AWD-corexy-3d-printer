# Drukarka AWD CoreXY, wersja 2.2

Złożenie: `zlozenie_v2.FCStd`. Widoki: `raport/widoki`. Nic nie jest jeszcze sprawdzone fizycznie.

## Zmiany po kontroli (etap 6)
**Nie drukuj starszych wersji:** `FL_mocowanie`, `FR_mocowanie`, `t022_blok`, `Z_lozysko_lewe`, `Z_lozysko_prawe`, `Z_lozysko_tyl`, `Z_ramie_tyl`. Pobierz je od nowa. Zmieniły się też długości śrub.

**Wybierz długość śrub Tr8, zanim wydrukujesz ramiona:**
| Śruby | Ramiona | Skok |
|---|---|---|
| obecne 350 mm | `os_Z` | 287 mm |
| nowe 400 mm | `os_Z_400` | 331 mm, szyny Z podniesione o 14 mm |

Pozostałe części osi Z są wspólne.

## Zanim zaczniesz drukować
| Co zmierzyć | Założenie | Wstrzymuje |
|---|---|---|
| Długość belki karbonowej i otwory | 500 mm; 7,05/20,05 z lewej, 7,35/20,35 z prawej | oba uchwyty gantry |
| Gwint tulejek w płycie głowicy | M3 | `pasek_X` |
| Rozstaw otworów krańcówek | 9,5 mm, M2,5 | `krancowki` |
| Wózki osi Z | MGN15H, otwory 25×25 | ramiona Z |
| Długość silników Z | 40 mm | mocowania silników Z |
| Otwory szyny Y | 20 mm od końca | `zderzak_przod` |
| Offset BLTouch | ok. +20 mm w X | tylko ustawienia |

## Kolejność
1. **Próba:** `dodatki/szablon_belki_*`, jeden docisk z `pasek_X` i `narozny_3x90`. Sprawdź wymiary i skurcz.
2. **Przyrządy** z folderu `przyrzady`, potem rozbiórka i skręcenie ramy.
3. **Mocowania XY** z `parts_v2`. Uchwyty gantry dopiero po pomiarze belki.
4. **Oś Z** z `os_Z`, potem `krancowki` i `dodatki`.
5. Składanie, paski, poziomowanie: `raport/ETAP_3_instrukcje.md`.

Części musisz wydrukować, zanim rozbierzesz drukarkę.

## Części do druku
Pliki STL i 3MF są już ustawione do druku.

| Folder | Części | Podpory |
|---|---|---|
| `parts_v2` | RL i RR: sanie, wspornik wewn., wspornik zewn.; FL, FR, t022, t023; uchwyty gantry ×2 | t022, wsporniki zewnętrzne, uchwyty gantry |
| `os_Z` | ramiona ×3, mocowania silników ×3, łożyska ×3, gniazda kul ×3, narożnik stołu ×4 | sprawdź w slicerze |
| `os_Z_400` | 3 ramiona do śrub 400 mm, zamiast tych z `os_Z` | sprawdź w slicerze |
| `pasek_X` | docisk lewy i prawy, podkładka ×4 | nie |
| `krancowki` | uchwyt krańcówek | tak |
| `dodatki` | zderzak przedni ×2, prowadnica wiązki, płytka ADXL, tulejka stołu | nie |
| `dodatki`, TPU | zderzak tylny ×4 | nie |
| `przyrzady` | dowolny filament, lista w `MONTAZ_RAMY.md` | nie |

**ASA:** warstwa 0,2 mm, pierwsza 0,15 mm, 6 obrysów, 7 warstw góra i dół, żyroid min. 60% (jak w pracy, s. 42). `t022`, `t023`, `FR`, ramiona Z i `pasek_X`: 100%. Uchwyty gantry min. 70%. Zamknięta komora, brim 5–8 mm. Dyszę 240–260 °C i stół 100–110 °C dobierz według opisu filamentu.

## Dokumenty
| Plik | Co zawiera |
|---|---|
| `LISTA_CZESCI.md` | co dokupić, poszukać, wykorzystać ponownie |
| `przyrzady/MONTAZ_RAMY.md` | rama krok po kroku |
| `printer_cfg_propozycje.txt` | ustawienia do Klippera, do ręcznego przeniesienia |
| `raport/ETAP_6_double_check.md` | **kontrola obliczeń, tabela śrub, strojenie Klippera** |
| `raport/ETAP_1..5` | uchwyty, symulacja, instrukcje, osiągi, sztywność |
