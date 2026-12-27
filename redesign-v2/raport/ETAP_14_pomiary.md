# Etap 14: pomiar obecnej drukarki

**Żadna część się w tym etapie nie zmieniła.** Powstała instrukcja pomiarowa, przyrządy do druku, arkusz i przebudowa projektu z wyników. Nic nie było drukowane ani mierzone.

**Druk mocowań jest wstrzymany.** Teraz drukuj tylko `druk/POMIARY`. Kto ma już PLA 1, pomija POMIARY 2: to te same szablony belki.

## 1. Pliki
| Plik | Do czego |
|---|---|
| `POMIARY_STANU_OBECNEGO.pdf`, `.md` | instrukcja, 29 stron, rysunki z modelu |
| `POMIARY_formularz.csv`, `.pdf` | jeden formularz: 111 pozycji, w tym 69 koniecznych (●), zdjęcia i uwagi |
| `druk/POMIARY` | dwie płyty PLA na P2S, bez podpór |
| `INSTRUKCJA_MONTAZU.pdf`, część M | te same strony pomiarowe |
| `pomiary.json`, `skrypty/przebuduj.py` | wyniki i przebudowa projektu |

| Płyta | Części | Czas | Filament |
|---|---|---|---|
| POMIARY 1 | linijka od zera, sprawdzian rolek, sprawdzian rowka, 4 szablony wózków | 1 h 32 min | 43 g |
| POMIARY 2 | szablony belki, lewy i prawy | 11 min | 4 g |

## 2. Co się nie zgadza między modelem, pracą i wiadomościami
| Co | Rozbieżność | Pomiar |
|---|---|---|
| Długość belki karbonowej | 500 mm w modelu, 400 mm w wiadomości | M21 |
| Położenie szyny X | z przodu belki w modelu, na górze w pracy | M20 |
| Wózki Y | w starym modelu mają długość MGN15C, nowy projekt zakłada MGN15H | M15, M16 |
| Otwory szyny Y od końca | 25 mm i 15 mm w starym modelu, 20 mm w nowym projekcie | M14 |

Między ściankami starych wózków Y model ma 457 mm. Belka 500 mm się tam nie zmieści, 400 mm tak. **Dlatego M21 i M17 są najważniejsze.** Przy belce 400 mm uchwyty gantry muszą sięgnąć ok. 50 mm dalej z każdej strony. To nowa konstrukcja i nowe obliczenie sztywności.

## 3. Do poprawienia po pomiarach
- Uchwyty gantry i ich mocowanie do wózków Y.
- Zacisk paska: kanały są ok. 1,9 mm niżej, niż rolki prowadzą pasek (514,0 i 530,6 wobec 515,9 i 532,6 mm).
- Połączenie głowicy z wózkiem X, jeżeli obecna płyta nie pasuje. **To założenie do potwierdzenia:** tak rozumiem „mocowanie głowicy”. Samej głowicy i mocowania BLTouch nie zmieniam.

## 4. Przebudowa z pomiarów
1. `python przebuduj.py --arkusz POMIARY_formularz.csv` wczytuje arkusz i dzieli wyniki na grupy.
2. `python przebuduj.py --buduj` przelicza części, złożenie, kontrole, płyty i PDF. Pracuje w folderze `przebudowa`, obecnych plików nie rusza.
3. `python przebuduj.py --porownaj` wypisuje, które części się zmieniły.

**Przelicza się samo, w podanym zakresie:**

| Pomiar | Zakres | Co zmienia |
|---|---|---|
| M23, M24, otwory belki | ±2 mm | uchwyty gantry, szablony belki |
| M21, długość belki | 496–504 mm | gniazdo belki w uchwytach, złożenie |
| M64a, otwory krańcówki | 9–10,5 mm | uchwyt krańcówek |
| M53, silnik XY | 34–50,5 mm | tylko model silnika i luz nad nim |

**Reszta nie przelicza się sama.** Wynik w tolerancji mieści się w regulacji. Wynik poza nią zatrzymuje przebudowę i sam zmieniam konstrukcję.

## 5. Próby przebudowy
- **Pusty formularz:** 91 brył bez różnic, kontrole montażu i kolizji bez błędów.
- **Przykładowe wartości** (belka 498,5 mm, inne otwory belki i krańcówki): zmieniło się 5 właściwych brył, czyli oba uchwyty gantry, oba szablony belki i uchwyt krańcówek.
- **Belka 400 mm:** przebudowa zatrzymuje się i wskazuje zmianę konstrukcji.
- **Liczba zamieniona przez Excel na datę:** skrypt jej nie przyjmuje, tylko pokazuje do sprawdzenia.
- Generowanie płyt i PDF z pomiarów: niesprawdzone. Sprawdzę je na prawdziwych wynikach.
