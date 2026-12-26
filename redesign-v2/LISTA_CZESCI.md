# Lista części całej drukarki (wersja 2)

Źródła: **praca** = praca inżynierska, **model** = złożenie CAD, **cfg** = printer.cfg, **założenie** = przyjąłem, sprawdź.

## 1. Dokupić
| Część | Szt. | Do czego | Może być w Anetach (szacunek) |
|---|---|---|---|
| **Śruba trapezowa Tr8x8 (skok 8 mm, 4-zwojna), 400 mm** | 3 | oś Z; prosta, z gładkim lub sfazowanym końcem. Nie bierz Tr8x2 ani 450 mm | nie, 345 mm za krótkie |
| Łożysko 608 (8×22×7) | 3 | górne podparcie śrub Tr8 | nie ma w spisie |
| Kula stalowa Ø10 | 3 | podparcie stołu | nie ma |
| Kołek stalowy Ø5×20 | 6 | rowki V pod kule | nie ma |
| Sprężyna Ø10×25: zielona narzędziowa ISO 10243 albo do stołu drukarki | 3 (+2) | docisk stołu do kul | może, po próbie na wadze |
| Pręt gwintowany, 3 odcinki po 65 mm; M4 do sprężyny zielonej, M5 do innej | 1 m | docisk stołu | nie ma |
| Nakrętka samohamowna M5 (lub M4) | 3 | docisk stołu | nie ma |
| **Rurka Ø5×7 mm, aluminium albo mosiądz** (w środku 5–5,2) | 10 cm | tuleje rolek: 1,6 ×4, 3,6 ×2, 17,3 ×2, 19,4 ×2 | nie ma |
| Śruba M3x8 z łbem kulistym (ISO 7380) | 8 | docisk paska na karetce X; gwint M3 to założenie | nie ma |
| Podkładki regulacyjne M5: **wydrukuj** `podkladka_M5_*` 0,4 / 0,6 / 1,0 | po 10 | wysokość rolek, szpary przy słupkach | nie ma |
| Filament ASA | 3,1 kg | części drukarki: 2,6 kg z cięcia i 20% zapasu | nie ma |
| Filament PLA | 2 kg | prototypy i przyrządy, z cięcia 1,4 kg | nie ma |
| TPU 95A | 32 g | wkładki nóżek i zderzaki; zamiast wkładek guma 3 mm | nie ma |

**Opcjonalnie, ciężkie wydruki:** płyta aluminiowa 310×310×5–6 mm oraz 4 tulejki aluminiowe M3 ok. 13,8 mm zamiast sprężyn. Sprawdź najpierw moc grzałki.

**Usztywnienie ramy, w finalnym modelu:** 5 płaskowników stalowych 20×3 mm, po 1 m: cztery na krzyż na bokach, jeden z tyłu. Długości 679 mm ×4 i 653 mm ×1. Do tego 10 × M5x12.

**Elektronika i kable (etap 8):** 4 tulejki gwintowane M3, moduł MOSFET 24 V min. 25 A, bezpiecznik 15 A z oprawką i bezpiecznik termiczny stołu, jeśli stół bierze ponad 10 A. Do tego przewody z listy wiązek, `raport/ETAP_8_kable_elektronika.md`, rozdz. 4.

**Najkrótsza lista zakupów po odjęciu Anetów:** `raport/ETAP_9_czesci_z_Aneta.md`, rozdz. 5.

**Ceny, sklepy i zamienniki:** `raport/ETAP_10_dostepnosc_i_scinki.md`. Anety są dwie i rozebrane, więc kolumna o Anetach to tylko podpowiedź. Każdą taką część da się kupić.

**Nóżki:** M5x45 ×4, M5x16 ×16, nakrętki M5 ×8, nakrętki T M5 ×16, guma 3 mm albo TPU 5 mm. Pręt M8 nie jest już potrzebny.

**Ze ścinków 2020 (opcja):** 4 odcinki po 150–200 mm jako zastrzały, do tego M5x12 ×40 i nakrętki T ×40.

## 2. Śruby i drobnica
Komplet dla całej drukarki, razem z elektroniką, nóżkami i płaskownikami. Miejsca i podkładki: `INSTRUKCJA_MONTAZU.pdf`.

| Część | Potrzeba | Z zapasem |
|---|---|---|
| M5x12, DIN 912 | 35 | 40 |
| M5x14, DIN 912 | 48 | 55 |
| M5x14, ISO 7380 | 4 | 6 |
| M5x16, DIN 912 | 24 | 30 |
| M5x16, ISO 7380 | 1 | 2 |
| M5x20, DIN 912 | 4 | 6 |
| M5x30, DIN 912 | 8 | 10 |
| M5x35, DIN 912 | 10 | 12 |
| M5x40, DIN 912 | 2 | 3 |
| M5x45, DIN 912 | 8 | 10 |
| Nakrętka M5 | 39 | 45 |
| Nakrętka T M5 do profilu 2020, obrotowa lub wkładana z góry | 119 | 130 |
| Podkładka M5, 1 mm (DIN 125) | ok. 280 | 300 |
| w tym na osie rolek; wymiennie DIN 988 5×10×1 | 12 | 14 |
| M3x10 | 24 | 30 |
| M3x12 | 16 | 20 |
| M3x16 | 4 | 6 |
| Podkładka M3 | ok. 60 | 80 |
| M3x16 z niskim łbem + nakrętka T M3 | 2 | 3 |
| M3x16 lub M3x18 + nakrętka (wentylatory 4010) | 12–16 | 20 |
| M3x8 (Octopus) | 4 | 6 |
| M2,5x16 + nakrętka (krańcówki) | 4 | 6 |
| M2,5x10 (Raspberry Pi) | 4 | 6 |
| Opaski 2,5 mm (kliny paska) | 4 | 10 |
| Opaski zaciskowe do kabli | 20 | 40 |
| Taśma lub rzep 20 mm (zasilacze) | 4 | 4 |
| Klej epoksydowy | 1 | 1 |

Część z tych śrub masz z obecnej drukarki, więc najpierw policz swoje. Śruby kątowników ramy są poza tabelą.

## 3. Wykorzystać ponownie
| Część | Szt. | Źródło | Może być w Anetach (szacunek) |
|---|---|---|---|
| Profile 2020: 620 mm ×4, 490 mm ×12, 500 mm ×1 | 17 | model | nie ma |
| Kątowniki ramy | wszystkie obecne | praca | nie ma |
| Rama stołu 2020: 300 mm ×2, 260 mm ×2 | 4 | praca, model | nie ma |
| Stół aluminiowy 310×310×3, mata magnetyczna, płyta robocza | 1 kpl. | praca, model | nie ma |
| Śruby M3 ze sprężynami pod płytą grzewczą | 4 | praca; w modelu są 3 sprężyny, brakującą dołóż | sprężyny: tak, ta sama wysokość |
| Silniki XY NEMA17, 48 mm, 0,59 Nm | 4 | praca | nie, za słabe |
| Silniki Z NEMA17 | 3 | praca; długość 40 mm z modelu, sprawdź | zapas, sprawdź prąd |
| Koła GT2 20T, otwór 5 mm | 4 | praca, model | nie, 6 mm |
| Rolki t022 i t023 (Ø18×12, otwór 5) | 2 | model | nie ma |
| Rolki gantry: 2 zębate T20, 2 łożyskowe | 4 | model | nie ma |
| Pasek GT2 9 mm (włókno szklane) | 2 pętle | praca; długość sprawdź przy montażu | nie, 6 mm |
| Szyny MGN15 osi Y, 400 mm, z wózkami H | 2 | model, Twoja odpowiedź | nie ma |
| Szyny MGN15 osi Z, 400 mm, z wózkami | 3 | praca, model; wózki H (otwory 25×25) to założenie | nie ma |
| Szyna i wózek osi X | 1 | model (MGN9H) | nie ma |
| Belka karbonowa 20×20 | 1 | Ty; model ma 500 mm | nie ma |
| Sprzęgła 5/8 mm | 3 | praca, model | zapas, 2 szt. |
| Nakrętki kasujące luz (klocek 34×33×12) | 3 | praca, model; zostają, jeśli gładko wkręcają się na nowe śruby | nie |
| Płyta głowicy z tulejkami gwintowanymi | 1 | model, Twoja odpowiedź | nie ma |
| Głowica Dragon Burner, Dragon HF, Sherpa Mini | 1 | praca, model | nie ma |
| BLTouch z obecnym mocowaniem | 1 | Ty | nie ma |
| Krańcówki X i Y | 2 | cfg, Ty; rozstaw otworów 9,5 mm to założenie | zapas, 3 szt. |
| ADXL345 | 1 | cfg | nie ma |
| Octopus Max EZ, 4× TMC5160, 4× TMC2209, Raspberry Pi 4 | 1 kpl. | praca; README podaje Octopus Pro | nie |
| Zasilacze 24 V 600 W i 48 V 250 W oraz 5 V do Pi | 3 | praca, Ty; wymiary do zmierzenia | nie, 12 V |
| Wentylatory 4010 elektroniki | 3–4 | Ty, z obecnej drukarki, więc napięcie pasuje | tylko na wyjściu 12 V |

## 4. Odpada
- Magnesy pod kule: trzymają sprężyny, gniazda zostają puste
- 3 śruby Tr8 350 mm
- Stare mocowania 4 silników XY, 3 silników Z i 3 mocowania stołu
- Oba stare uchwyty gantry (nowe mają ścianki min. 2 mm przy rolkach)
- Płaskownik 20×260×5 pod stołem
- Stary uchwyt krańcówek, sonda KlickyNG z dokiem i uchwytem

## 5. Do wydruku z ASA (2,6 kg)

Gotowe płyty: `druk/ASA`, kolejność w `DRUK_KROK_PO_KROKU.md`.

| Folder | Części |
|---|---|
| `parts_v2` | 10 mocowań XY |
| `parts_v2` | oba uchwyty gantry: **wstrzymane do pomiaru belki** |
| `os_Z` | 13 części osi Z i stołu (w tym narożnik ×4) |
| `os_Z_400` | 3 ramiona |
| `pasek_X` | 2 dociski, `klin_paska` ×4 |
| `krancowki` | uchwyt krańcówek X/Y |
| `elektronika` | taca Octopusa, płyta wentylatorów, płytka Pi, półka 5 V, `zasilacz_wspornik_P` ×2 i `_L` ×2, dystans ×2 (ok. 0,9 kg). Osłony `_wzor` dopiero po pomiarze |
| `kable` | siodło głowicy, 2 uchwyty pętli stołu, kotwy opasek ×25, osłony rowka i przepusty według potrzeb |
| `nozki` | góra ×4, dół ×4, wkładka TPU ×4 |
| `zastrzaly` | opcja: złącze A ×4, B ×4 |
| `dodatki` | zderzak przedni ×2, prowadnica wiązki i PTFE, płytka ADXL, tulejka stołu |

Z TPU: `zderzak_tyl_TPU` ×4. Z dowolnego filamentu: `szablon_belki_lewy`, `szablon_belki_prawy`, przyrządy z folderu `przyrzady`.

## 6. Jak trzyma się płyta grzewcza
Kule podpierają **ramę stołu**. Płyta grzewcza nadal stoi na ramie na 4 śrubach M3 ze sprężynami, więc **sprężyny są potrzebne, 4 sztuki**.
- Otwory w narożnikach mają Ø5, a śruba Ø3, więc płyta może się przesunąć o 1 mm. Przy nagrzaniu o 80 K na 240 mm rośnie o ok. 0,44 mm.
- Punkt stały jest jeden: lewy przedni narożnik, z tulejką `tulejka_stolu` (Ø4,8/Ø3,2). W pozostałych trzech tulejki nie wkładaj.
- Śruby dociągnij tylko do ściśnięcia sprężyn o ok. 1/3. Najpierw ustaw trzy, czwartą podprowadź do styku.
