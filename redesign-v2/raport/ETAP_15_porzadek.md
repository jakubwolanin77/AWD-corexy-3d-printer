# Etap 15: porządek w folderze projektu

**Nic nie zostało usunięte, a oryginały Jakuba są nietknięte.** Mapa całości: `CZYTAJ_NAJPIERW.txt` w głównym folderze projektu.

## 1. Co doszło w głównym folderze
- `CZYTAJ_NAJPIERW.txt`: co i gdzie, co drukować teraz, czego jeszcze nie.
- `POMIARY_OD_JAKUBA/zdjecia` i `POMIARY_OD_JAKUBA/wyniki`: miejsce na zdjęcia i formularz. Są poza repo i nie trafiają na GitHuba.
- `SKROTY`: 8 skrótów do najczęściej używanych plików.

## 2. Co przeniosłem
135 plików i folderów, tylko moje, do `claude-work/_archiwum`. Pełna lista „skąd, dokąd” jest w `_archiwum/PRZENIESIONE.csv`.

| Co | Dokąd w `_archiwum` |
|---|---|
| `stare_v1`, `stare_v2`, `skill_test` | te same nazwy |
| 34 skrypty użyte raz i `commit_druk.sh` | `skrypty_jednorazowe` |
| logi | `logi` |
| kopie FreeCAD `.FCBak` | `kopie_FreeCAD` |
| obrazki z kontroli | `podglady_robocze` |
| szkice układu | `szkice` |
| stary arkusz pomiarów | `stare_arkusze` |
| puste `parts_C`, `pomiary`, `projekty_3mf` | `puste_foldery` |

## 3. Co zostawiłem na miejscu
- **Foldery części, `druk`, `instrukcja`, `raport`.** Te nazwy są wpisane w skryptach, PDF i na GitHubie. Numerowanie folderów groziło zepsuciem przebudowy z pomiarów, więc zamiast tego jest mapa i skróty.
- **Skrypty** `.py`: importują się nawzajem i muszą leżeć razem.
- **`AWD-corexy-3d-printer`**: korzysta z niego moja kopia robocza gałęzi. Przeniesienie zerwałoby połączenie.

## 4. Kontrola po przeniesieniu
- 393 pliki części i płyt: bez zmian.
- Instrukcja pomiarowa i formularz: wygenerowane ponownie, tekst identyczny.
- Symulacja w FreeCAD (część C): działa, te same kolizje i mapa pola. Przy luzie 2,2 mm podaje inną pozycję stołu niż zapis sprzed ostatniego złożenia.
- Pełnej przebudowy nie uruchamiałem.

## 5. Kandydaci do usunięcia, do decyzji Jakuba
| Co | Rozmiar | Uwaga |
|---|---|---|
| `Printer (…).FCStd` bez „(1)” | 51 MB | identyczny z plikiem „(1)” |
| `claude-work/_archiwum` | 126 MB | stare wersje i pliki robocze |
| `claude-work/cache/pla_kopia` | 63 MB | 24 pliki identyczne z `druk/PLA` |
| `claude-work/gantry_X_assembly.step`, `frame_with_Y_rails.step` | 54 MB | eksport starego modelu, da się odtworzyć |
| `claude-work/cache/edge_tmp`, `edge14`, dwa `*_tmp.pdf` | 33 MB | pliki tymczasowe z tworzenia PDF |
| **Razem** | **ok. 327 MB** | |

Nie usuwaj: `.venv-cad` (1,5 GB), reszty `cache` i `printer_copy.FCStd`. Potrzebują ich skrypty przebudowy i obliczeń.
