# Drukarka AWD CoreXY, wersja części V3

**Teraz: zmierz obecną drukarkę.** Otwórz `POMIARY_STANU_OBECNEGO.pdf`.

1. Wydrukuj `druk/POMIARY/POMIARY_1` (ok. 1 h 32 min, 43 g PLA). POMIARY 2 pomiń, jeżeli masz szablony belki z PLA 1.
2. Zmierz drukarkę taką, jaka stoi, ze starymi mocowaniami.
3. Wypełnij jeden formularz: `POMIARY_formularz.csv` albo wydruk `POMIARY_formularz.pdf`. Odeślij go razem ze zdjęciami.
4. Dopasuję cały projekt i podmienię pliki. **Dopiero wtedy drukuj mocowania.**

Montaż i serwis: `INSTRUKCJA_MONTAZU.pdf`. Projekt sprawdziłem w modelu CAD, jeszcze nie na maszynie.

![](raport/widoki_final/01_izo_przod.png)

## Drukuj tylko części V3
W etapie 12 zmieniły się prawie wszystkie części. Jeśli coś wydrukowałeś wcześniej, sprawdź tabelę w `raport/ETAP_12_final.md`, rozdział 5. Stare warianty są w folderze `nieaktualne`.

## Druk mocowań jest wstrzymany
PLA 2–12, ASA i TPU zależą od pomiarów. Najwięcej zmieni długość belki karbonowej: w modelu ma 500 mm, a w wiadomości było 400 mm.

## Foldery
| Folder | Co w nim jest |
|---|---|
| `druk` | gotowe płyty dla P2S i profile; teraz tylko `druk/POMIARY` |
| `parts_v2` | mocowania silników XY i uchwyty gantry, V3 |
| `os_Z_400`, `os_Z` | ramiona do śrub 400 mm (wybrane); pozostałe części osi Z i stołu |
| `pasek_X`, `krancowki`, `dodatki`, `tuleje` | zacisk paska, krańcówki, drobne części, tuleje rolek |
| `elektronika`, `kable`, `nozki`, `zastrzaly` | uchwyty elektroniki, wiązki, nóżki, opcjonalne złącza |
| `przyrzady` | przyrządy do pomiaru i do składania ramy |
| `raport`, `instrukcja` | raporty etapów; rysunki do instrukcji |
| `nieaktualne` | stare warianty, **nie drukuj** |

Te foldery nazywają się tak samo lokalnie i na GitHubie.

## Dokumenty
| Plik | Co zawiera |
|---|---|
| `POMIARY_STANU_OBECNEGO.pdf` (też `.md`) | jak zmierzyć obecną drukarkę, z rysunkami |
| `POMIARY_formularz.csv`, `.pdf` | jeden formularz na wyniki, uwagi i zdjęcia, numery M1, M2… |
| `pomiary.json` | te same wyniki dla skryptów; `przebuduj.py` liczy z nich cały projekt |
| `INSTRUKCJA_MONTAZU.pdf` (źródło `.md`, rysunki w `instrukcja`) | montaż, serwis, śruby, pliki do druku |
| `DRUK_KROK_PO_KROKU.md` i `druk/` | gotowe płyty na Bambu Lab P2S, profile, kolejność |
| `LISTA_CZESCI.md` | co dokupić, poszukać, wykorzystać ponownie |
| `printer_cfg_propozycje.txt` | ustawienia do Klippera, do ręcznego przeniesienia |
| `raport/ETAP_15_porzadek.md` | co przeniosłem, co można usunąć |
| `raport/ETAP_14_pomiary.md` | przyrządy do pomiaru, co wyszło z porównania modelu z pracą |
| `raport/ETAP_13_tuleje_przymiary_stol.md` | tuleje rolek, nowe przymiary, stół, druk |
| `raport/ETAP_12_final.md` | finalna kontrola, zmiany części, nowa dynamika |
| `raport/ETAP_6`, `ETAP_7` | obliczenia, strojenie Klippera, limity |
| `raport/ETAP_8`, `ETAP_9`, `ETAP_10`, `ETAP_11` | kable, części z Aneta, sklepy, nóżki |
