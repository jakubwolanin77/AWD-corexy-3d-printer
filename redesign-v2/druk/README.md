# Pliki do druku: Bambu Lab P2S, dysza 0,4 mm

Pocięte w Bambu Studio 2.9 profilem producenta dla P2S. Czas i masa pochodzą z wyniku cięcia. **Nic nie było jeszcze drukowane.**

> **Teraz drukuj tylko `POMIARY/`.** Mocowania (PLA 2–12, ASA, TPU) czekają na dopasowanie projektu do pomiarów.

## Najpierw: pomiar obecnej drukarki

| Nr | Plik w `POMIARY/` | Części | Czas | Filament | Podpory |
|---|---|---|---|---|---|
| 1 | `POMIARY_1_Male_przyrzady_do_pomiaru` | linijka od zera, sprawdzian rolek, sprawdzian rowka, 4 szablony wózków | 1:32 | 43 g | brak |
| 2 | `POMIARY_2_Szablony_belki` | szablon lewy i prawy (to samo co PLA 1) | 0:11 | 4 g | brak |

**Masz już wydrukowaną PLA 1? Pomiń płytę 2, to te same szablony.** Zostaje jedna płyta: `POMIARY_1`.

Jak mierzyć: `../POMIARY_STANU_OBECNEGO.pdf`. Wyniki: `../POMIARY_formularz.csv`.

## Prototypy PLA: po dopasowaniu projektu

| Nr | Plik w `PLA/` | Części | Czas | Filament | Podpory |
|---|---|---|---|---|---|
| 1 | `PLA_1_Szablony_belki` | szablon lewy i prawy | 0:11 | 4 g | brak |
| 2 | `PLA_2_Zacisk_paska` | 2 dociski, 4 × klin_paska | 0:45 | 8 g | brak |
| 3 | `PLA_3_Naroznik_ramy` | narozny_3x90, 1 szt. | 4:50 | 138 g | w otworach i przy ścianie |
| 4 | `PLA_4_Uchwyt_krancowek` | uchwyt XY | 1:09 | 28 g | tak, pod półkami |
| 5 | `PLA_5_FL_mocowanie` | FL | 2:02 | 49 g | przy otworach w ścianie |
| 6 | `PLA_6_Komplet_RL` | sanie i 2 wsporniki | 3:29 | 97 g | tak, pod prowadnicą sań |
| 7 | `PLA_7_Uchwyty_gantry_po_szablonie_belki` | oba uchwyty | 3:29 | 100 g | tak, dużo |

Razem ok. 16 godzin i 425 g PLA. Układ na płycie i podpory (niebieskie) widać w `rysunki/`.

**Pliki z tej tabeli zmienią się po pomiarach.** Poczekaj na nową wersję.

## Przyrządy, części ASA i TPU

Pełny opis każdej płyty z rysunkiem: `../DRUK_KROK_PO_KROKU.md`.

| Płyta | Zawartość | Szt. | Czas | Filament |
|---|---|---|---|---|
| PLA 1 | Szablony belki | 2 | 0:11 | 4 g |
| PLA 2 | Zacisk paska | 6 | 0:45 | 8 g |
| PLA 3 | Narożnik ramy, pierwszy z czterech | 1 | 4:50 | 138 g |
| PLA 4 | Uchwyt krańcówek | 1 | 1:09 | 28 g |
| PLA 5 | Mocowanie FL | 1 | 2:02 | 49 g |
| PLA 6 | Komplet RL | 3 | 3:29 | 97 g |
| PLA 7 | Uchwyty gantry | 2 | 3:29 | 100 g |
| PLA 8 | Tuleje do próby | 26 | 0:48 | 5 g |
| PLA 9 | Małe przymiary i szablon tulei | 6 | 5:31 | 142 g |
| PLA 10 | Narożniki ramy, pozostałe 3 | 3 | 14:30 | 412 g |
| PLA 11 | Wzorce wysokości i siodła | 6 | 10:05 | 279 g |
| PLA 12 | Listwy rozstawu szyn, po przekątnej | 2 | 5:44 | 152 g |
| ASA 1 | Sanie, sprawdzenie skurczu | 2 | 3:52 | 77 g |
| ASA 2 | Silniki Z1 i Z3 | 2 | 17:15 | 391 g |
| ASA 3 | Silnik Z2, łożyska Z | 4 | 12:13 | 272 g |
| ASA 4 | Uchwyty gantry, po pomiarze belki | 2 | 6:10 | 128 g |
| ASA 5 | Przód XY lity: FR, T22, T23 | 3 | 5:38 | 144 g |
| ASA 6 | FL, krańcówki, narożniki stołu | 6 | 7:01 | 150 g |
| ASA 7 | Ramiona Z i gniazda kul, lite | 6 | 11:50 | 354 g |
| ASA 8 | Nóżki | 8 | 6:54 | 141 g |
| ASA 9 | Tylne wsporniki RL i RR | 4 | 10:13 | 212 g |
| ASA 10 | Zacisk paska i podkładki | 40 | 1:26 | 14 g |
| ASA 11 | Kable | 33 | 3:41 | 87 g |
| ASA 12 | Uchwyty zasilaczy | 6 | 15:17 | 341 g |
| ASA 13 | Płyta wentylatorów, Pi, półka 5 V | 3 | 4:40 | 114 g |
| ASA 14 | Taca Octopus | 1 | 6:57 | 169 g |
| TPU 1 | Wkładki nóżek i zderzaki | 8 | 2:18 | 32 g |

**Nie drukuj ASA, dopóki nie zapiszesz pomiarów z PLA 1–7.** Płyta ASA 4 czeka na pomiar belki. Po płycie ASA 1 zmierz skurcz i potnij resztę od nowa.

TPU 95A idzie ze szpuli zewnętrznej, nie z AMS.

## Jak wydrukować
1. Otwórz w Bambu Studio plik **`.3mf` bez „gcode” w nazwie** (Plik → Otwórz projekt). Ma już ułożone części i ustawienia.
2. Sprawdź trzy rzeczy:
   - drukarka: Bambu Lab P2S, dysza 0,4 mm;
   - płyta: **Textured PEI**. Jeśli masz inną, zmień ją na liście;
   - filament: w projekcie jest `Generic PLA`. Przypisz go do swojej szpuli w AMS, a dla PLA Bambu wybierz jej profil.
3. Kliknij „Potnij płytę” i obejrzyj pierwszą warstwę oraz podpory.
4. Drukuj.

Plik `.gcode.3mf` to ta sama płyta już pocięta, do podglądu. Do druku lepszy jest projekt, bo Studio dopasuje go do Twojej szpuli i AMS. W repozytorium są tylko podglądy PLA 1–7.

## Profile
Leżą w `profile/`. Projekty mają je w sobie, więc import jest potrzebny tylko do własnych części: Plik → Importuj → Importuj konfiguracje.

| Profil | Na bazie | Co zmieniłem |
|---|---|---|
| `AWD PLA prototyp` | 0.20mm Standard @BBL P2S | 3 obrysy, wypełnienie 15%, gyroid |
| `AWD PLA przyrzady` | 0.20mm Standard @BBL P2S | 4 obrysy, 7 warstw góra i dół, 40%, gyroid |
| `AWD ASA konstrukcja` | 0.20mm Standard @BBL P2S | 6 obrysów, 7 warstw góra i dół, 60%, gyroid, brim 5 mm |
| `AWD ASA gantry 70`, `AWD ASA lite 100`, `AWD ASA lekkie 40` | jw. | wypełnienie 70%, 100% i 40% (lekkie: 4 obrysy) |
| `AWD PLA zacisk paska` | 0.12mm High Quality @BBL P2S | 3 obrysy, 100% |

- Temperatury, chłodzenie i prędkości są z profilu producenta: PLA 220 °C, stół 55 °C.
- Otworów celowo nie powiększam. Prototyp ma pokazać, jak wychodzą na Twojej drukarce.
- Narożnik ma więcej wypełnienia, bo po sprawdzeniu zostaje jako przyrząd do ramy.
- Podpory włączasz osobno: importowany profil ich nie ustawia.

## Co przymierzyć i zapisać

| Nr | Przymierz | Zapisz | Idź dalej, gdy |
|---|---|---|---|
| 1 | rantami do końca i boku belki, z obu stron | odczyt środka każdego otworu od końca belki; długość belki: zaznacz z obu stron kreskę 50 mm, zmierz odległość kresek i dodaj 100 mm | znasz 4 odczyty i długość |
| 2 | docisk na płycie głowicy, pasek zębami w rowki, klin za pasek | czy zęby wchodzą w rowki, czy M3 trafia w tulejki, czy klin trzyma | pasek nie wysuwa się przy mocnym pociągnięciu ręką |
| 3 | na narożu ramy, kątownikiem stalowym | szczelina na 100 mm w każdej z 3 płaszczyzn | szczelina najwyżej 0,1 mm; wtedy dodrukuj 3 szt. |
| 4 | na lewym profilu Y, z krańcówkami | rozstaw otworów krańcówek (założyłem 9,5 mm), czy karetka trafia w dźwignię | obie krańcówki klikają ręką |
| 5 | na lewym przednim rogu ramy, z silnikiem | luz na profilu 2020, czy M5 przechodzi bez wiercenia, dojście klucza 4 mm | część leży płasko i silnik wchodzi |
| 6 | na lewym tylnym rogu; sanie przesuń po wsporniku | czy sanie chodzą bez zacinania, czy nakrętki M5 wchodzą w gniazda, wysokość koła względem paska | przesuw jest równy na całej podziałce |
| 7 | na wózkach Y, z belką i rolkami | luz belki z obu stron, trafienie M5 w otwory, wysokość każdej rolki i czy się kręci | nic nie trzeba dociskać siłą |

**PLA tylko do przymiarki.** Nie napinaj na nim pasków do końca i nie zostawiaj przy grzanym stole.

Zmierz też suwmiarką jeden wymiar zewnętrzny i jeden otwór w każdej części. Z tych liczb poprawię finalną wersję.
