# Drukarka AWD CoreXY, wersja części V3

**Zacznij od `INSTRUKCJA_MONTAZU.pdf`:** montaż krok po kroku z rysunkami, serwis, śruby i pliki do druku. Całość sprawdzona w modelu CAD, jeszcze nie na maszynie.

![](raport/widoki_final/01_izo_przod.png)

## Drukuj tylko części V3
W etapie 12 zmieniły się prawie wszystkie części. Jeśli coś wydrukowałeś wcześniej, sprawdź tabelę w `raport/ETAP_12_final.md`, rozdział 5. Stare warianty są w folderze `nieaktualne`.

## Zanim zaczniesz drukować
| Co zmierzyć | Założenie | Wstrzymuje |
|---|---|---|
| Długość belki karbonowej i otwory | 500 mm; 7,05/20,05 z lewej, 7,35/20,35 z prawej | **oba uchwyty gantry** |
| Gwint tulejek w płycie głowicy | M3 | `pasek_X` |
| Rozstaw otworów krańcówek | 9,5 mm, M2,5 | `krancowki` |
| Wózki osi Z | MGN15H, otwory 25×25 | ramiona Z |
| Długość silników Z | 40 mm | mocowania silników Z |
| Otwory szyny Y | 20 mm od końca | `zderzak_przod` |
| Offset BLTouch | ok. +20 mm w X | tylko ustawienia |

## Kolejność
1. Wydrukuj prototypy PLA 1–7 z `druk/PLA` i zapisz pomiary.
2. Wydrukuj przyrządy (PLA 8–12), potem płyty ASA i TPU po kolei. Opis: `DRUK_KROK_PO_KROKU.md`.
3. Składaj według instrukcji.

## Dokumenty
| Plik | Co zawiera |
|---|---|
| `INSTRUKCJA_MONTAZU.pdf` (źródło `.md`, rysunki w `instrukcja`) | montaż, serwis, śruby, pliki do druku |
| `DRUK_KROK_PO_KROKU.md` i `druk/` | gotowe płyty na Bambu Lab P2S, profile, kolejność |
| `LISTA_CZESCI.md` | co dokupić, poszukać, wykorzystać ponownie |
| `printer_cfg_propozycje.txt` | ustawienia do Klippera, do ręcznego przeniesienia |
| `raport/ETAP_13_tuleje_przymiary_stol.md` | tuleje rolek, nowe przymiary, stół, druk |
| `raport/ETAP_12_final.md` | finalna kontrola, zmiany części, nowa dynamika |
| `raport/ETAP_6`, `ETAP_7` | obliczenia, strojenie Klippera, limity |
| `raport/ETAP_8`, `ETAP_9`, `ETAP_10`, `ETAP_11` | kable, części z Aneta, sklepy, nóżki |
