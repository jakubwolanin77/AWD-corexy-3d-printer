# Etap 3: składanie, poziomowanie, pierwsze uruchomienie

> **Etap 12:** zastępuje to `INSTRUKCJA_MONTAZU.pdf`. Naciąg: 50 Hz, śruby blokady są teraz od góry.

> **Aktualizacja:** śruby 400 mm, nowe limity przyspieszeń i naciąg są w `ETAP_7_400mm_i_szybkosc.md`. Wartości poniżej zostają do porównania.

> **Uwaga:** etap 6 poprawił część tych danych. Obowiązuje `ETAP_6_double_check.md`.

## 1. Rama z przyrządami
![Skręcanie ramy](skrecanie_ramy.png)

Pełna kolejność jest w `przyrzady/MONTAZ_RAMY.md`. Najważniejsze:
1. Sprawdź przyrządy kątownikiem stalowym i suwmiarką. Drukuje je krzywa drukarka.
2. Kątowniki najpierw dokręć lekko. Dopiero gdy przekątne się zgadzają, dokręć do końca, na krzyż.
3. Lewą szynę ustaw jako bazę, prawą dopasuj do niej listwą.

## 2. Napęd XY
1. Koła na wałach: piasta do silnika, środek paska 16,0 mm od czoła silnika.
2. Przykręć mocowania do profili Y. Szpary przy słupkach wypełnij podkładkami, nie dociągaj części śrubą.
3. Belkę ustaw równo między ściankami gniazd. Ma mieć ok. 2 mm do paska z obu stron.
4. Rolki t022 i t023 ustaw podkładkami na wysokość kół, dokładność ±0,3 mm.
5. Każdy odcinek koło–gantry ma być równoległy do szyny. Zmierz odległość paska od szyny z przodu i z tyłu. Różnica najwyżej 0,3 mm, koryguj przesunięciem silnika w X (±2 mm).
6. Przesuń gantry ręką do obu zderzaków. Nic nie może ocierać.

## 3. Napięcie pasków
Praca podaje 45–55 Hz dla odcinka 0,46 m, czyli 26–38 N. Częstotliwość zależy od długości odcinka, dlatego mierz **przednie odcinki poprzeczne**, bo ich długość się nie zmienia:

| Pętla | Odcinek | Długość | 26 N | 32 N (cel) | 38 N |
|---|---|---|---|---|---|
| dolna | silnik FR – rolka t022 | 507 mm | 41 Hz | **45 Hz** | 50 Hz |
| górna | silnik FL – rolka t023 | 512 mm | 40 Hz | **45 Hz** | 49 Hz |

Poluzuj 4 śruby M5 pod saniami, dokręcaj obie śruby napinające po równo i zablokuj sanie. Różnica między pętlami najwyżej 1 Hz. Po godzinie pracy zmierz ponownie.

## 4. Pierwsze uruchomienie
Trzymaj rękę na wyłączniku.
1. **Krańcówki:** `QUERY_ENDSTOPS`, naciśnij każdą palcem.
2. **BLTouch:** `BLTOUCH_DEBUG COMMAND=pin_down`, potem `pin_up`, potem `QUERY_PROBE`.
3. **Kierunki silników, paski zdjęte z kół:** po kolei `STEPPER_BUZZ STEPPER=stepper_x`, `stepper_x1`, `stepper_y`, `stepper_y1`. Ustal, która nazwa odpowiada któremu silnikowi.
   - Jedną pętlę napędzają silniki **RL i FR**, drugą **RR i FL**.
   - Oba silniki jednej pętli muszą kręcić się w tę samą stronę, patrząc z góry. Jeśli nie, odwróć `dir_pin` jednego z nich.
4. **Prąd.** W Twoim `printer.cfg` `stepper_x` i `stepper_y1` mają `run_current` 0,100 A, a pozostałe dwa 0,65 i 0,80 A. Makro bazowania podnosi potem prąd do 1,1 A. Po bazowaniu sprawdź `DUMP_TMC` dla wszystkich czterech, czy prąd jest jednakowy. Gdyby makro nie zadziałało, dwa silniki będą prawie luźne. Pliku nie zmieniałem.
5. **Paski założone:** ruch o 10 mm w X i Y przy prędkości 20 mm/s ze środka pola.
6. **Bazowanie:** najpierw Y, potem X. Gantry ma nacisnąć krańcówkę, zanim dotknie zderzaka.

## 5. Poziomowanie stołu
1. Połóż ramę stołu na kulach. Ma leżeć bez kołysania.
2. Płytę ustaw na sprężynach tak, żeby odległość od ramy była w czterech rogach jednakowa do 0,3 mm. Trzy śruby ustaw, czwartą podprowadź do styku.
3. Zmierz offset sondy, wpisz `x_offset` i `y_offset`, a potem wykonaj `PROBE_CALIBRATE`.
4. `Z_TILT_ADJUST`. Trzy silniki Z ustawiają stół. Jeśli po 8 próbach rozrzut nadal przekracza 0,025 mm, sprawdź kolejność silników: przód-lewy, tył, przód-prawy.
5. `BED_MESH_CALIBRATE`, 7×7 punktów.

Punkty i wzory dla Twojego offsetu są w `printer_cfg_propozycje.txt`.

**Duże wydruki:**
1. Nagrzej stół i odczekaj 15–20 min, bo płyta 3 mm wygina się przy nagrzewaniu.
2. Bazowanie, `Z_TILT_ADJUST`, ponowne bazowanie Z.
3. Zrób siatkę na gorąco. Nie używaj siatki zrobionej na zimno.
4. Jeśli rozrzut siatki przekracza ok. 0,3 mm, popraw najpierw śruby płyty. Siatka ma wyrównać resztę, a nie cały błąd.
5. Pierwsza warstwa 0,25–0,3 mm.
