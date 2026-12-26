# Lista części całej drukarki (wersja 2)

Źródła: **praca** = praca inżynierska, **model** = złożenie CAD, **cfg** = printer.cfg, **założenie** = przyjąłem, sprawdź.

## 1. Dokupić
| Część | Szt. | Do czego |
|---|---|---|
| **Śruba trapezowa Tr8x8 (skok 8 mm, 4-zwojna), 400 mm** | 3 | oś Z; prosta, z gładkim lub sfazowanym końcem. Nie bierz Tr8x2 ani 450 mm |
| Łożysko 608 (8×22×7) | 3 | górne podparcie śrub Tr8 |
| Kula stalowa Ø10 | 3 | podparcie stołu |
| Kołek stalowy Ø5×20 | 6 | rowki V pod kule |
| Sprężyna naciskowa 1,2 × Ø10 × 25 mm, ok. 5 N/mm | 3 (+2) | docisk stołu do kul |
| Wkręt bez łba M5x60 lub pręt M5 | 3 | docisk stołu |
| Nakrętka samohamowna M5 | 3 | docisk stołu |
| Magnes neodymowy Ø10×5, min. 100 °C (np. N35SH) | 3 | opcjonalnie, sprężyny wystarczą |
| Śruba M3x8 z łbem kulistym (ISO 7380) | 8 | docisk paska na karetce X; gwint M3 to założenie |
| Podkładki regulacyjne M5: 0,2 / 0,5 / 1 mm | po 10 | wysokość rolek, szpary przy słupkach |
| Filament ASA | ok. 2,2 kg | części drukarki (masa pełnych brył, realnie mniej) |
| Dowolny filament (PETG, ASA) | ok. 1,2 kg | przyrządy do ramy, tylko na czas składania |

**Opcjonalnie, ciężkie wydruki:** płyta aluminiowa 310×310×5–6 mm oraz 4 tulejki aluminiowe M3 ok. 13,8 mm zamiast sprężyn. Sprawdź najpierw moc grzałki.

**Opcjonalnie, usztywnienie ramy:** 4 płaskowniki stalowe 20×3 mm, na krzyż na lewym i prawym boku, ok. 70 cm każdy (dotnij po przymiarce), oraz 8 śrub M5 z nakrętkami T. Obliczenia: `raport/ETAP_5_sztywnosc.md`.

## 2. Poszukać u siebie (drobnica)
Długości poprawione w etapie 6. Miejsca i liczba podkładek: `raport/ETAP_6_double_check.md`, rozdział 5.

| Część | Szt. |
|---|---|
| M5x12 | 15 |
| M5x14 | 48 |
| M5x16 | 4 |
| M5x16 z łbem kulistym, ISO 7380 (t022) | 1 |
| M5x18 | 2 |
| M5x25 | 8 |
| M5x30 | 6 |
| M5x40 | 2 |
| M5x45 | 4 |
| Nakrętka M5 | 23 |
| Nakrętka T M5 do profilu 2020, **obrotowa lub wkładana z góry** | 75 |
| Podkładka M5, 1 mm | 150 |
| M3x10 | 26 |
| M3x12 | 16 |
| M3x16 | 4 |
| Podkładka M3 | 70 |
| M3x16 z niskim łbem + nakrętka T M3 (zderzaki przednie) | 2 |
| M2,5x16 + nakrętka (krańcówki) | 4 |
| Opaski zaciskowe | 20 |
| Klej epoksydowy (kule, kołki, magnesy) | 1 |

Do przyrządów użyj tych samych śrub M5 i nakrętek T, zanim trafią do części.

## 3. Wykorzystać ponownie
| Część | Szt. | Źródło |
|---|---|---|
| Profile 2020: 620 mm ×4, 490 mm ×12, 500 mm ×1 | 17 | model |
| Kątowniki ramy | wszystkie obecne | praca |
| Rama stołu 2020: 300 mm ×2, 260 mm ×2 | 4 | praca, model |
| Stół aluminiowy 310×310×3, mata magnetyczna, płyta robocza | 1 kpl. | praca, model |
| Śruby M3 ze sprężynami pod płytą grzewczą | 4 | praca; w modelu są 3 sprężyny, brakującą dołóż |
| Silniki XY NEMA17, 48 mm, 0,59 Nm | 4 | praca |
| Silniki Z NEMA17 | 3 | praca; długość 40 mm z modelu, sprawdź |
| Koła GT2 20T, otwór 5 mm | 4 | praca, model |
| Rolki t022 i t023 (Ø18×12, otwór 5) | 2 | model |
| Rolki gantry: 2 zębate T20, 2 łożyskowe | 4 | model |
| Pasek GT2 9 mm (włókno szklane) | 2 pętle | praca; długość sprawdź przy montażu |
| Szyny MGN15 osi Y, 400 mm, z wózkami H | 2 | model, Twoja odpowiedź |
| Szyny MGN15 osi Z, 400 mm, z wózkami | 3 | praca, model; wózki H (otwory 25×25) to założenie |
| Szyna i wózek osi X | 1 | model (MGN9H) |
| Belka karbonowa 20×20 | 1 | Ty; model ma 500 mm |
| Sprzęgła 5/8 mm | 3 | praca, model |
| Nakrętki kasujące luz (klocek 34×33×12) | 3 | praca, model; zostają, jeśli gładko wkręcają się na nowe śruby |
| Płyta głowicy z tulejkami gwintowanymi | 1 | model, Twoja odpowiedź |
| Głowica Dragon Burner, Dragon HF, Sherpa Mini | 1 | praca, model |
| BLTouch z obecnym mocowaniem | 1 | Ty |
| Krańcówki X i Y | 2 | cfg; rozstaw otworów 9,5 mm to założenie |
| ADXL345 | 1 | cfg |
| Octopus Max EZ, 4× TMC5160, 4× TMC2209, Raspberry Pi 4 | 1 kpl. | praca; README podaje Octopus Pro |
| Zasilacze 24 V 600 W i 48 V 250 W | 2 | praca |

## 4. Odpada
- 3 śruby Tr8 350 mm
- Stare mocowania 4 silników XY, 3 silników Z i 3 mocowania stołu
- Oba stare uchwyty gantry (nowe mają ścianki min. 2 mm przy rolkach)
- Płaskownik 20×260×5 pod stołem
- Stary uchwyt krańcówek, sonda KlickyNG z dokiem i uchwytem

## 5. Do wydruku z ASA (ok. 2,2 kg pełnych brył)
| Folder | Części |
|---|---|
| `parts_v2` | 10 mocowań XY |
| `parts_v2` | oba uchwyty gantry: **wstrzymane do pomiaru belki** |
| `os_Z` | 13 części osi Z i stołu (w tym narożnik ×4) |
| `os_Z_400` | 3 ramiona |
| `pasek_X` | 2 dociski, podkładka ×4 |
| `krancowki` | uchwyt krańcówek X/Y |
| `dodatki` | zderzak przedni ×2, prowadnica wiązki i PTFE, płytka ADXL, tulejka stołu |

Z TPU: `zderzak_tyl_TPU` ×4. Z dowolnego filamentu: `szablon_belki_lewy`, `szablon_belki_prawy`, przyrządy z folderu `przyrzady`.

## 6. Jak trzyma się płyta grzewcza
Kule podpierają **ramę stołu**. Płyta grzewcza nadal stoi na ramie na 4 śrubach M3 ze sprężynami, więc **sprężyny są potrzebne, 4 sztuki**.
- Otwory w narożnikach mają Ø5, a śruba Ø3, więc płyta może się przesunąć o 1 mm. Przy nagrzaniu o 80 K na 240 mm rośnie o ok. 0,44 mm.
- Punkt stały jest jeden: lewy przedni narożnik, z tulejką `tulejka_stolu` (Ø4,8/Ø3,2). W pozostałych trzech tulejki nie wkładaj.
- Śruby dociągnij tylko do ściśnięcia sprężyn o ok. 1/3. Najpierw ustaw trzy, czwartą podprowadź do styku.
