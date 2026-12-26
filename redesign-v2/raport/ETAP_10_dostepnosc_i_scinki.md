# Etap 10: części z polskich sklepów i ścinki profili

> **Etap 12:** płaskowników jest pięć (doszedł tylny), długości 653–679 mm. Nóżki nie używają już M8.

Ceny sprawdzone **26.12.2026**, brutto, bez wysyłki. **[P]** = odczytane ze strony sklepu, **[S]** = tylko z wyników wyszukiwania, sprawdź przed zakupem.

## 1. Co kupić
| Część | Szt. | Cena | Gdzie | Uwagi |
|---|---|---|---|---|
| **Śruba T8x8, 400 mm, z nakrętką** | 3 | 17,80 zł [P] | [abc-rc](https://abc-rc.pl/pl/products/sruba-trapezowa-t8x8-400mm-nakretka-z-brazu-thsl-400-8d-8605.html) | szukaj „T8x8", „THSL-400-8D" lub „4 zwoje". Opis „skok 2 mm" bywa mylący, dopytaj |
| Łożysko 608 ZZ | 3 | ok. 1–6 zł [S] | sklepy z łożyskami | – |
| Kulka łożyskowa 10 mm | 3 | paczka 100 szt. ok. 23–29 zł [S] | Allegro, łożyska | zapytaj o sztuki |
| Kołek 5×20 DIN 6325 | 6 | 10 szt.: ceny nie znalazłem; 100 szt. ok. 28–43 zł [S] | [Neron](https://www.sklep.neronpila.pl/5x20-Kolki-walcowe-hartowane-DIN-6325-10szt-p44372) | typowy wymiar |
| Sprężyna docisku | 3 | 6,50 zł [P] | [Metalmedia](https://sklep.metalmedia.pl/pl/p/LLG-10x25-zielona-sprezyna-miekka-lekkie-obciazenie-ladunek-Indexa-IND4608000A/11986) | patrz rozdz. 2 |
| Pręt gwintowany 1 m do szpilek docisku | 1 | M5: ok. 2–6 zł [S] | market, hurtownia śrub | M4 albo M5, zależnie od sprężyny |
| Śruby M5 ISO 7380 | wg listy | 0,07–0,18 zł/szt. [P] | [Bejmet](https://bejmet-nierdzewne.pl/pl/c/M5/336) | są 10, 12, 14, 16, 20, 25, 30, 35, 40, 45; **nie ma 18** |
| Śruby M3x8, M3x10 | wg listy | ok. 0,10 zł/szt. [S] | Bejmet | M3x12 i M3x16 też typowe |
| Nakrętka młoteczkowa M5, rowek 6 | wg listy | 6,50 zł / 10 szt. [P] | [abc-rc](https://abc-rc.pl/pl/menu/majsterkowanie/konstrukcje-profilowe/nakretki-do-profili-2397.html) | M3 i M4: 3,90 zł / 10 |
| Płaskownik 20×3×1000 mm | 4 | ok. 6–9 zł [S] | Neron, e-materials, Erli | najlepsze usztywnienie, rozdz. 3 |
| Tulejki M3 do wtapiania | 8 | 100 szt. ok. 40–50 zł [S] | Allegro, Amazon.pl | dopasuj otwór do kupionych |
| Moduł MOSFET 12–24 V, 25–30 A | 1 | od ok. 26 zł [S] | Amazon.pl, sklepy CNC | nie IRF520, ma tylko 5 A |
| ASA Spectrum 1 kg | ok. 3,3 kg pełnych brył | 149,90 zł/kg [S] | [x-kom](https://www.x-kom.pl/p/637760-filament-do-drukarki-3d-spectrum-asa-dark-grey-1kg.html) | przy 40% wypełnienia zużyjesz mniej |

Nie znalazłem pewnej ceny: nakrętek samohamownych M5, śrub M4x8, oprawki bezpiecznika 15 A, podkładek DIN 988.

**Bezpiecznik termiczny:** popularny KSD9700 ma tylko **5 A**. Nie wpinaj go w przewód stołu. Może przerywać sygnał z płyty do modułu MOSFET, ale nie ochroni, gdy sam moduł się zewrze. Do obwodu mocy potrzebny jest element na min. 15 A z podaną wartością dla **prądu stałego**. Takiego nie znalazłem.

## 2. Zamienniki
| Było | Jest | Pliki |
|---|---|---|
| Sprężyna 1,2×10×25 | dowolna Ø10×25, ustawiona **na 4 kg na wadze kuchennej** | bez zmian |
| M5x60 bez łba | odcinek pręta gwintowanego, 65 mm | bez zmian |
| M5x18 (2 szt., FR) | M5x20 i 4 podkładki zamiast 2 | bez zmian |
| Podkładki DIN 988 0,2/0,5/1 | drukowane `podkladka_M5_0_4`, `_0_6`, `_1_0` albo zwykłe 1 mm | nowe, w `dodatki` |
| Magnesy | niepotrzebne | – |

**Sprężyna docisku, dwie możliwości:**
- **Zielona narzędziowa 10×25** (10 N/mm): ściśnij o 4 mm, do 21 mm. Otwór ma 4,5 mm, więc użyj pręta, nakrętki T, nakrętek i podkładek **M4**.
- **Żółta sprężyna do stołu drukarki 10×25**, także z Aneta: bierz tylko taką, przez którą przechodzi M5 albo M4. Sztywności nikt nie podaje, więc długość ustal wagą. Nie może być ściśnięta do końca.

Dłuższa szpilka ma w najniższym położeniu stołu ok. 65 mm do dołu ramy, więc o nic nie zawadzi.

## 3. Ścinki profili
Policzone dla drukarki stojącej na nóżkach z gumą 3 mm, z elektroniką z tyłu.

| Wariant | Kołysanie w Y | Koszt |
|---|---|---|
| bez usztywnień | 12 Hz | – |
| 4 ścinki 2020 po 150 mm | 17 Hz | złącza, ok. 40 śrub i nakrętek T |
| 4 ścinki 2020 po 200 mm | 19 Hz | jw. |
| **4 płaskowniki 20×3 na krzyż, boki** | **35 Hz** | **ok. 28 zł** i 8 śrub |
| pręty M8 na krzyż | 35 Hz | 8 prętów i złączki |
| płaskowniki i ścinki razem | 35 Hz | bez zysku |

**Wniosek:** płaskowniki są dwa razy skuteczniejsze i tańsze, bo same nakrętki T do ścinków kosztują ok. 26 zł. Ścinki mają sens tylko wtedy, gdy śruby i nakrętki już masz.

- **Wariant minimalny:** 4 odcinki 2020 po 150–200 mm, w tylnych narożach lewego i prawego boku, u góry i na dole. Przodu nie da się tak wzmocnić, bo stoją tam szyny i mocowania Z.
- Złącza: `zastrzaly/zastrzal_zlacze_A` ×4 i `_B` ×4. Ścinek ucinasz prosto, bez skosu i bez gwintowania. Na każde złącze 5 × M5x12 i 5 nakrętek T.
- Zastrzały mieszczą się w grubości ramy. Tylko blacha złącza wchodzi 5 mm do środka. Pod pleksę nic nie wystaje. Kolizji 0.
- **3030 i 2040:** nie na zastrzały. 3030 wystawałby poza ramę, a o sztywności i tak decydują złącza. 2040 zostaw na uchwyt szpuli lub półkę.
- Osi X (ok. 15 Hz na nóżkach) żaden z tych wariantów nie poprawia. Pomaga dopiero usztywnienie tyłu i góry razem, z etapu 5, albo przykręcone panele.

**Poprawka do etapu 9:** pręty M8 wychodzą tak samo dobrze jak płaskowniki. Częstotliwości z etapu 5 (20 i 50 Hz) dotyczyły ramy przykręconej na sztywno i bez zasilaczy z tyłu.

## 4. Szacunki zamiast pomiarów
Zasilaczy i płyty nie da się zmierzyć, więc przyjąłem typowe wymiary, a uchwyty mają zapas.

| Element | Szacunek | Uchwyt przyjmie |
|---|---|---|
| Zasilacz 24 V 600 W | 225 × 124 × 41 (LRS-600) | szer. 80–130, dług. 190–260 mm, wysokość do 60 mm |
| Zasilacz 48 V 250 W | 215 × 115 × 30 (LRS-350) | jw. |
| Zasilacz 5 V do Pi | ok. 80 × 50 × 30 | do 110 × 60 mm, na opaskach |
| Octopus ze sterownikami | do 29 mm nad laminatem | do ok. 35 mm; z `wentylatory_dystans_5` do ok. 40 mm |

- Zasilacz stoi na półce i trzyma go **taśma lub rzep 20 mm**, po jednej na wspornik. Otwory w obudowie są niepotrzebne. Taśmą nie zasłaniaj wentylatora.
- Jeśli otwory M4 pasują, użyj też śrub. Najwyżej 3 mm w głąb.
- Z dystansami 5 mm daj śruby M3x16 zamiast M3x10.

## 5. Pobierz od nowa z `elektronika`
- **`zasilacz_wspornik_P` ×2 i `zasilacz_wspornik_L` ×2** zastępują `zasilacz_wspornik`. Starego nie drukuj.
- Nowe: `wentylatory_dystans_5` ×4, opcjonalnie.
- Taca, płyta wentylatorów, płytka Pi, dystans 20 i półka 5 V: bez zmian.

## 6. Źródła
Sklepy z tabeli oraz [sprężyna Ø10×25 z drutu 1,0](https://kontakt-sa.pl/elementy-zlaczne/19273-sprezyna-naciskowa-10mm-srz-10mm-dl-25mm.html): jest tania (1,25 zł [P]), ale wg moich obliczeń za miękka na 40 N. Obliczenia ramy: `skrypty/zastrzaly.py`, `skrypty/zas2.py`.
