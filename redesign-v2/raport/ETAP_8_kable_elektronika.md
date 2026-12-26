# Etap 8: elektronika, kable, miejsce na komorę

> **Etap 12:** zmieniły się śruby z rozdziału 8 (aktualne w `INSTRUKCJA_MONTAZU.pdf`, krok 22). Płyta wentylatorów ma teraz M5. Tylne mocowania silników wystają o 6 mm bardziej: 42 mm z lewej i 38 mm z prawej. Wycięcia w bocznej pleksie zostaw o 6 mm większe.

Oparte na schemacie z pracy (Załącznik 1, rys. 81, rozdz. 4.5) i `printer.cfg`. Klicky zastępuje BLTouch. To projekt sprawdzony w CAD, jeszcze nie na maszynie. Oznaczenie [S] = szacunek.

## 1. Najważniejsze: grzanie stołu
**Stół bierze 12,5 A (praca, Tab. 3), a wyjście stołu w płycie ma 10 A ciągłe i 12 A chwilowe** (instrukcja BTT, s. 6). Na schemacie stół jest podłączony prosto do BED-OUT.

- **Zalecenie:** zewnętrzny moduł MOSFET na 24 V DC, min. 25 A ciągłe z radiatorem. BED-OUT tylko nim steruje, a prąd stołu płynie z zasilacza przez osobny bezpiecznik 15 A.
- Najpierw zmierz rezystancję zimnej grzałki. 24 V podzielone przez omy to prąd: powyżej 2,4 Ω mieścisz się w 10 A.
- `max_power` w Klipperze tego nie rozwiązuje: ogranicza średnią moc, a w impulsie płynie pełny prąd.
- Dodaj **bezpiecznik termiczny** na spodzie stołu, w szereg z grzałką, na min. 15 A prądu stałego. Popularny KSD9700 ma tylko 5 A, patrz `ETAP_10_dostepnosc_i_scinki.md`.

## 2. Gdzie co jest
W modelu CAD nie było elektroniki, więc zaproponowałem miejsce: **za tyłem ramy**, poza przyszłą komorą. Wszystko trzyma się na śrubach M5 i nakrętkach T, bez wiercenia.

![Tył](elektronika_tyl.png)

| Element | Miejsce, patrząc od tyłu | Część |
|---|---|---|
| Octopus Max EZ | prawa góra; zasilanie płyty wychodzi w stronę zasilaczy, USB na zewnątrz | `taca_Octopus_Max_EZ` |
| Wentylatory 4010, 3–4 szt. | nad sterownikami, dmuchają na radiatory, wylot bokami i przez okno | `wentylatory_4x4010` |
| Raspberry Pi 4 | pod Octopusem, USB do środka, zasilanie od góry | `plytka_Raspberry_Pi4` |
| Zasilacz 24 V | lewy dół | `zasilacz_wspornik_P`, `_L`, `zasilacz_dystans_20` |
| Zasilacz 48 V | lewy środek | jak wyżej |
| Zasilacz 5 V do Pi | lewa góra, na opaskach | `zasilacz_5V_polka` |

**Wentylatory:** TMC5160 siedzą w gniazdach 1, 2, 4 i 9. Obsadź trzy miejsca: skrajne od strony zasilania, środkowe w górnym rzędzie i to w dolnym. Czwarte jest opcjonalne. Rozstaw otworów 32 mm to typowa wartość dla 4010, sprawdź na swoich.

**Zanim wydrukujesz:**
- Wysokość płyty ze sterownikami to szacunek. Założyłem najwyżej 29 mm nad laminatem [S], wentylatory są na 40 mm.
- Zasilaczy nie trzeba mierzyć. Wspornik ma półkę i szczeliny na taśmę 20 mm, a zakres wymiarów jest w `ETAP_10_dostepnosc_i_scinki.md`, rozdz. 4.
- Jeśli użyjesz śrub, M4 mogą wejść w zasilacz **najwyżej 3 mm**. M4x8 z podkładką wchodzi na 2,6 mm.
- `oslona_230V_*_wzor` to **wzory** pod LRS. Nie drukuj, dopóki nie znasz wymiarów i miejsca wentylatora w zasilaczu.
- Wersja 80 lub 120 mm: zmień `WENT`, średnicę i rozstaw w `mke.py` (71,5 i 105 mm).

## 3. Kable ruchome
![Ruch](kable_ruch.png)

| | Głowica | Stół |
|---|---|---|
| Rozwiązanie | luźny łuk nad ramą | pętla w kształcie U za stołem |
| Długość części ruchomej | **560 mm** | **350 mm** |
| Najmniejszy promień | 65 mm | 51 mm |
| Zakres | cały X/Y | cały skok Z 331 mm |
| Najwyżej / najniżej | 885 mm, czyli 265 mm nad ramą | 51 mm od dołu ramy |
| Uchwyt ruchomy | `wiazka_glowica`, opaska wokół silnika ekstrudera | `stol_petla_ruchomy` |
| Uchwyt stały | istniejąca `prowadnica_wiazki_PTFE` | `stol_petla_staly` |

- Głowicy i BLTouch nie zmieniam: siodło trzyma się tylko opaską 4,8 mm.
- Do wiązki głowicy dołóż drut sprężysty 1–1,2 mm. Bez niego łuk może opaść inaczej, niż policzyłem.
- Dla przewodu silikonowego 2,5 mm² (Ø3,4) typy pokrewne mają zalecenie 15 średnic, czyli 51 mm. Mały łańcuch o promieniu 28–38 mm byłby za ciasny. Dlatego pętla, a nie łańcuch.
- XT60 daj przy ruchomym uchwycie, za opaskami, żeby nie pracował na zginanie.
- Kontrola: 8525 porównań w całym ruchu X, Y, Z, **0 kolizji**. Pole robocze bez zmian. Poza własnymi uchwytami wiązki mają wszędzie min. 8 mm luzu.

## 4. Lista wiązek
Długości z trasy w modelu, z zapasem 10% + 150 mm. Przed cięciem przyłóż sznurek.

| Wiązka | Od–do (schemat) | Żyły, mm² | Klasa | Trasa | Długość |
|---|---|---|---|---|---|
| Silnik tył lewy | Motor 1/2/4/9 | 4 × 0,8, skręcone parami | 48 V | tył, środkowa belka | 0,45 m |
| Silnik tył prawy | jw. | jw. | 48 V | jw. | 0,75 m |
| Silnik przód lewy | jw. | jw. | 48 V | lewy profil Y | 1,0 m |
| Silnik przód prawy | jw. | jw. | 48 V | prawy profil Y, tył | 1,3 m |
| Silniki Z: lewy / prawy / tył | Motor 7/6/5 | 4 × 0,5 | 24 V | dolna rama, tylne słupki | 1,4 / 1,7 / 0,95 m |
| Ekstruder | Motor 8 | 4 × 0,5 FLRY | 24 V | głowica | 1,45 m |
| Grzałka głowicy | HE0, PF6 | 2 × 1 | moc 24 V | głowica | 1,45 m |
| PT1000 | TH0, PB0 | 2 × 0,14–0,35 | sygnał | głowica | 1,45 m |
| Wentylatory głowicy, 3 szt. | FAN0–2: PA6, PA5, PA4 | 6 × 0,35 | 24 V | głowica | 1,45 m |
| BLTouch | złącze Probe/BLTouch | 5 × 0,14–0,35 | sygnał | głowica | 1,45 m |
| Stół | BED-OUT lub MOSFET | 2 × 2,5 silikon | moc 24 V | pętla stołu | 0,7 m |
| Termistor stołu | TB, PB1 | 2 × 0,14 | sygnał | pętla stołu | 0,7 m |
| PE stołu | punkt PE | 1 × 2,5 silikon | ochronny | pętla stołu | 0,7 m |
| Krańcówki X, Y | PF0, PF3 | 2 × 2 × 0,14 | sygnał | lewy tył | 0,55 m |
| Wentylatory elektroniki | PA3 | 2 × 0,35 | 24 V | przy płycie | 0,3 m |
| 24 V → płyta | POWER i BED-POWER | 2 × 2 × 2,5 | moc 24 V | tył | 0,65 m |
| 48 V → płyta | MOTOR-POWER | 2 × 2,5 | 48 V | tył | 0,55 m |
| GND 24 V – GND 48 V | wg schematu | 1 × 2,5 | wspólna masa | przy zasilaczach | 0,3 m |
| 5 V → Pi | USB-C | gotowy kabel | 5 V | tył | 0,6 m |
| Pi → Octopus, ADXL, kamera | USB | gotowe kable | USB | tył; ADXL tylko na czas pomiaru | – |

Który z silników XY to x, x1, y i y1, sprawdź na maszynie przed odpięciem. Oznacz każdy przewód.

**Rozdzielenie tras:** 230 V tylko w lewym dolnym rogu, patrząc od tyłu. Silniki 48 V górą tacy, głowica i sygnały dołem. Krzyżuj je pod kątem prostym. W rowki profili wchodzą `kotwa_opaski` (wsuń i obróć o 90°) oraz `oslona_rowka_200`. Kotwę wydrukuj najpierw jedną: szczelinę 5,2 mm wziąłem z modelu.

## 5. Schemat kontra stan obecny
| Element | Schemat | Teraz | Co zrobić |
|---|---|---|---|
| Sonda | KlickyNG, PC15 | BLTouch | złącze Probe: 5 V, GND, sterowanie **PB14**, sygnał **PB15**. Te same piny są zakomentowane w Twoim `printer.cfg`. Usuń `[probe]` na PC15 |
| Krańcówki X/Y | brak | PF0, PF3 | dorysować |
| Wentylatory elektroniki | brak | PA3 | dorysować |
| PT1000 | TH0 | bez zmian | zworka PT1000 na TH0 musi być założona (instrukcja, s. 10) |
| Czujnik filamentu | brak | w cfg zakomentowany PC15 | po usunięciu Klicky pin jest wolny |
| Płyta | Octopus Max EZ | README: Octopus Pro | przyjąłem Max EZ, bo tak podają praca i schemat |

## 6. Bezpieczeństwo
Na schemacie nie widać 230 V, bezpiecznika ani PE. Praca opisuje je na s. 81. Podłączeń 230 V nie projektowałem, zrób je sam zgodnie z przepisami albo zleć elektrykowi.

1. Wejście: gniazdo IEC z bezpiecznikiem i wyłącznikiem dwubiegunowym, odciążenie lub dławica, tulejki na linkach, zakryte zaciski.
2. PE do obu metalowych zasilaczy, ramy i **płyty stołu**. Profile są anodowane, więc pod oczkiem zdrap powłokę i zmierz przejście. Drugi profil z wydrukiem pośrodku może nie mieć styku.
3. Bezpiecznik na każdej gałęzi: stół 15 A, płyta 24 V 10 A, silniki 48 V 5–7,5 A [S, dobierz do przewodu i zasilacza].
4. Zasilacze włączaj i wyłączaj razem. Nigdy nie odłączaj silnika ani masy pod napięciem.
5. Zworki HV sprawdź **przed** włączeniem 48 V: tylko gniazda 1, 2, 4 i 9. TMC2209 tego napięcia nie wytrzyma.

## 7. Miejsce na komorę z pleksi
Pomiar w całym ruchu, względem zewnętrznych płaszczyzn profili (530 × 530 × 620 mm):

| Strona | Co wystaje | Ile | Gdzie |
|---|---|---|---|
| Lewa | tylne mocowanie silnika XY | 36 mm | przy tylnym słupku, wys. 462–558 mm |
| Lewa | sam tylny silnik | 17 mm | wys. 532–580 mm |
| Lewa | uchwyt gantry, przednie mocowania, pasek | 9 mm | cała głębokość, wys. 462–549 mm |
| Prawa | tylne mocowanie silnika XY | 32 mm | wys. 462–575 mm |
| Prawa | rolka, przednie mocowanie, uchwyt gantry | 8 mm | cała głębokość, wys. 425–549 mm |
| Przód | ramiona i wózki Z | 9 mm | X 14–37 i 473–496 mm, cały skok |
| Góra | uchwyt wiązki / łuk wiązki | 30 / 265 mm | tył / cała góra |
| Tył | mocowania osi | 0 | – |
| Tył | elektronika | ok. 81 mm | cały tył do wys. 499 mm |
| Dół | nic | 0 | – |

**Panele:**
- **Boki i przód:** na dystansach `dystans_pleksi_15` (15 mm). Zostaje 6 mm luzu do ruchomych części. Przy obu tylnych silnikach wycięcie ok. 60 × 130 mm z nakładką.
- **Tył:** pleksa 3 mm wchodzi między ramę a tacę, śruby o 3 mm dłuższe. Przepusty `przepust_polowka_13` i `_8` w otworach 26 mm.
- **Góra:** albo daszek wysoki na min. 300 mm, albo później osobny projekt z niskim prowadzeniem wiązki. Płaskiej pokrywy na ramie z tą wiązką nie położysz.

**Czy cofnąć tylne wsporniki?** Nie polecam. Pasek biegnie za słupkiem, więc sam silnik i tak wystaje 17 mm. Węższy wspornik dałby najwyżej 15–19 mm, kosztem śrub, które trzymają naciąg. Wycięcie i tak będzie potrzebne.

**Temperatura:** typowe silniki NEMA17 mają dopuszczalne otoczenie do 50 °C, a paski Gates GT2 do ok. 82 °C. Przy komorze powyżej 50 °C mierz obudowy silników XY i trzymaj je poniżej ok. 80 °C, bo stoją na ASA. Jeśli wyjdzie więcej, zmniejsz prąd lub dodaj radiator z wentylatorem. Zasilacze i Pi zostają poza komorą.

## 8. Śruby
| Miejsce | Śruby |
|---|---|
| Taca (4), Pi (2), półka 5 V (2), uchwyty pętli (4) | 12 × M5x12, po 2 podkładki, nakrętka T |
| Wsporniki zasilaczy do słupka zewnętrznego | 4 × M5x14, 1 podkładka, nakrętka T |
| Wsporniki zasilaczy do słupka środkowego, przez dystans | 4 × M5x35, 2 podkładki, nakrętka T |
| Zasilacze | 4 taśmy lub rzepy 20 mm; opcjonalnie M4x8 z podkładką |
| Octopus | 4 × M3x8 + tulejka gwintowana M3 |
| Płyta wentylatorów | 4 × M3x10 + tulejka gwintowana M3 |
| Wentylatory | 4 na sztukę: M3x16 lub M3x18 + nakrętka |
| Raspberry Pi | 4 × M2,5x10, wkręcane w wydruk |
| Przepust | 4 × M3x10 + nakrętka na komplet |

Otwory na tulejki mają Ø4,2 mm. Przy innych tulejkach zmień wymiar w `mke.py`.

## 9. Źródła
- Praca inżynierska, rozdz. 4.4–4.6, Tab. 3, Załącznik 1.
- [Octopus Max EZ](https://github.com/bigtreetech/Octopus-Max-EZ): instrukcja, rysunek wymiarowy, STEP. Płyta 160 × 100, otwory 150 × 90 mm.
- [Rysunek Raspberry Pi 4B](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf).
- [LRS-600](https://www.meanwell.com/Upload/PDF/LRS-600/LRS-600-SPEC.PDF), [LRS-350](https://www.meanwell.com/Upload/PDF/LRS-350/LRS-350-SPEC.PDF): tylko jako wzór wymiarów.
- [LAPP ÖLFLEX HEAT 180 SiF](https://products.lappgroup.com/artno=0051104PDF), [SiHF, zginanie 15 średnic](https://products.lappgroup.com/artno=0046020PDF), [łańcuchy igus](https://blog.igus.ca/wp-content/uploads/2025/08/E2-Micro_Mini_E2000-2025.pdf).
- Silniki: [Joy-it NEMA17-01](https://www.joy-it.net/files/files/Produkte/NEMA17-01/NEMA17-01_Datasheet_2025-11-24.pdf); paski: [Gates](https://www.gates.com/content/gates/us/en/power-transmission/synchronous-belts/rubber-synchronous-belts.p.9396-000000-000000.html). Oba tylko ze streszczenia wyszukiwarki.
- Nie znalazłem: wysokości płyty ze sterownikami, rysunku 4010, promienia gięcia FLRY-B.
