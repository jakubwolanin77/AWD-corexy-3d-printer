# Etap 1: uchwyty

> **Uwaga:** etap 6 poprawił część tych danych. Obowiązuje `ETAP_6_double_check.md`.

| Część | Regulacja | Uwagi |
|---|---|---|
| `uchwyt_krancowek_XY` | ±3 mm w X, Y i Z | jeden uchwyt przy lewym profilu Y, z tyłu; X naciska płyta głowicy, Y naciska lewy uchwyt gantry |
| `zderzak_przod` ×2 | ±3 mm | na szynie Y, przykręcony przez otwór szyny |
| `zderzak_tyl_TPU` ×4 | klejony | na tylnych wspornikach, na wysokości wózka |
| `prowadnica_wiazki_PTFE` | ±3 mm | na tylnym górnym profilu: rurka Ø4 i wiązka do Ø12 |
| `plytka_ADXL` | otwory ±1,2 mm | na dwie opaski do głowicy |
| `szablon_belki_lewy`, `_prawy` | – | próba przed drukiem uchwytów gantry |

Mocowania BLTouch i głowicy nie zmieniałem.

## Belka karbonowa: czeka na pomiar
| Wielkość | Model |
|---|---|
| Długość belki | 500 mm |
| Odległość ścianek w starych uchwytach | 514,2 mm, czyli ok. 7 mm luzu na stronę |
| Otwory od lewego końca | 7,05 i 20,05 mm |
| Otwory od prawego końca | 7,35 i 20,35 mm |

- Opis z luzem 1 mm oznaczałby belkę ok. 512 mm. Między tylnymi paskami jest jednak tylko 504,3 mm miejsca, więc taka belka weszłaby w paski. Dlatego 500 mm jest bardziej prawdopodobne, ale to wniosek z modelu, nie pomiar.
- **Wersja 2.1:** belka jest przesunięta o 0,6 mm w lewo, więc ma po 2,15 mm do paska z obu stron. W modelu po prawej było 1,55 mm. Przy montażu ustaw belkę równo między ściankami.
- W nowych uchwytach ścianka jest 1 mm od końca belki, a otwory są fasolkami ±1 mm.
- Po pomiarze zmień w `mk2.py` wartości `BELKA_L`, `BELKA_SR`, `OTW_L`, `OTW_P`, `GNIAZDO_LUZ` i uruchom `mk2.py`, a potem `parts2.py`.

**Szablon:** przyłóż go rantami do końca i boku belki. Podziałka przy oknie ma parzyste milimetry po jednej stronie i nieparzyste po drugiej. Długie kreski to miejsca otworów z modelu. Osobna kreska leży dokładnie 50 mm od końca belki: zaznacz ją z obu stron, zmierz odległość kresek i dodaj 100 mm.

## Założenia do sprawdzenia
- Mikroprzełącznik: 2 otwory M2,5 co 9,5 mm, punkt zadziałania 8,8 mm od osi otworów.
- Tulejki gwintowane w płycie głowicy: M3.
- Otwory szyny Y: 20 mm od końca.
- Płytka ADXL: otwory co 15,2 mm.
