# Drukarka AWD CoreXY: montaż i serwis

Wersja części: **V3**. Rysunki są liczone z modelu CAD. Całość sprawdzona w modelu, **jeszcze nie na maszynie**.

**Jak czytać rysunki:** pomarańczowe i kreskowane to część, którą zakładasz. Niebieskie to przyrząd, a na rysunkach 21 i 24 kable i drugi pasek. Szare już stoi. Strzałka pokazuje ruch części. Kod na wydruku (np. RL, FR, Z1) jest taki sam jak na rysunku.

**Strony:** lewa i prawa, patrząc od przodu. R = tył, F = przód, L = lewa, druga litera R = prawa. Z1 = lewa, Z2 = tył, Z3 = prawa. Strzałka na saniach RL i RR wskazuje przód.

## Zanim zaczniesz

**Zmierz przed drukiem:**

| Co | Założyłem | Wstrzymuje |
|---|---|---|
| Długość belki karbonowej i otwory | 500 mm; 7,05/20,05 z lewej, 7,35/20,35 z prawej | **oba uchwyty gantry, krok 6** |
| Gwint tulejek w płycie głowicy | M3 | dociski paska |
| Rozstaw otworów krańcówek | 9,5 mm, M2,5 | uchwyt XY |
| Wózki osi Z | MGN15H, otwory 25×25 | ramiona Z |
| Długość silników Z | 40 mm | mocowania Z1–Z3 |

**Narzędzia:** imbus 4 mm (M5, krótki i długi), 3 mm (M5 z łbem kulistym), 2,5 i 2 mm (M3), klucz płaski 8 mm, suwmiarka, miara 1 m, kątownik stalowy, poziomica, waga kuchenna, telefon z aplikacją do pomiaru częstotliwości, opaski, klej epoksydowy.

**Nakrętki T:** tylko **obrotowe (młoteczkowe) albo wkładane z góry**. Końce rowków zamykają słupki, więc nakrętek wsuwanych od końca po skręceniu ramy nie założysz. Przy obrotowych żadnej nie musisz wkładać wcześniej. Po dokręceniu sprawdź, czy nakrętka się obróciła: część nie może się ruszać.

**Śruba w rowku** ma wystawać z części 4,5–5,2 mm. Dłuższa oprze się o dno i nie dociśnie. Dlatego liczba podkładek ma znaczenie.

**Momenty dokręcania [szacunek, nie z pomiaru]:**

| Połączenie | Moment |
|---|---|
| M5, kątownik metalowy | 4–5 Nm |
| M5 przez wydruk z ASA, z podkładką | 2–2,5 Nm, czyli krótkim ramieniem klucza do wyraźnego oporu |
| M5 blokady sań | 2 Nm |
| M5 osi rolek | 1 Nm; widełki nie mogą się zginać, rolka ma się kręcić |
| M3 w silnik, wózek i szynę | 0,6–1 Nm |
| M3 docisku paska | 0,4–0,5 Nm |

ASA siada pod śrubą. **Dociągnij wszystko po dobie i po pierwszych 5 godzinach druku.**

**Kątowniki ramy, które nie wrócą na miejsce:**

- 4 dolne z przodu, na górze dolnego pierścienia: stoją tam silniki Z1 i Z3.
- 1 dolny przy środkowym tylnym słupku, z prawej strony: stoi tam Z2.
- 4 poziome w narożach profili środkowych: zastępują je mocowania XY.
- Kątowniki pod profilami Y zostają, ale 18,5 mm niżej razem z profilem.

# Część 1. Montaż od zera

## Krok 1. Dolny pierścień i słupki
![](instrukcja/01_rama_dol.png)

1. Sprawdź przyrządy: kąty kątownikiem stalowym, wysokości 100,00 i 118,50 suwmiarką.
2. Połącz dolny pierścień ze słupkami. Kątowniki dokręć lekko.
3. Załóż cztery `narozny_3x90` od zewnątrz i przykręć je do profili.
4. Zmierz obie przekątne po zewnętrznych narożach: **749,5 mm**, różnica najwyżej 0,5 mm.
5. Przełóż narożniki na górny pierścień i powtórz pomiar.
6. Przekątne czterech boków: **815,7 mm**, różnica najwyżej 0,5 mm.
7. Dopiero teraz dokręć kątowniki, na krzyż.

## Krok 2. Profile środkowe
![](instrukcja/02_wzorce_wysokosci.png)

1. Wstaw wzorzec między górny a środkowy profil przy obu słupkach. Dociśnij i dokręć.
2. Przód i tył: wzorzec **100**. Lewy i prawy: wzorzec **118,5**, czyli niżej niż dotąd.
3. Razem z tylnym profilem załóż środkowy słupek 500 mm.

![](raport/skrecanie_ramy.png)

## Krok 3. Szyny Y
![](instrukcja/03_szyny_Y.png)

1. Lewa szyna to baza. Koniec 31,5 mm od przedniej ściany tylnego słupka.
2. Siodło centruje szynę na profilu. Dokręcaj M3 od środka na zewnątrz i przesuwaj siodła.
3. Prawą szynę przykręć lekko. Skręconą listwę `rozstaw_szyn_A` i `_B` przyłóż z przodu, w środku i z tyłu. Ma wchodzić bez siły. Dokręć.
4. **Teraz załóż zderzaki przednie** `zderzak_przod` ×2, na przodzie szyn (M3x16 z niskim łbem i nakrętka T M3).

## Krok 4. Szyny Z
![](instrukcja/04_szyny_Z.png)

1. Rama stoi na płaskim blacie, **bez nóżek**.
2. Przód: klocek leży na dolnym profilu wysokością **39,5 mm**, szyna stoi na nim.
3. Tył: klocek stoi na blacie wysokością **63 mm**.
4. Dokręć szyny i wyjmij klocek.

## Krok 5. Silniki Z
![](instrukcja/05_silniki_Z.png)

1. Przykręć silniki do Z1, Z2, Z3 od dołu: M3x10 z podkładką, 4 na silnik.
2. Wsuń każde mocowanie od środka ramy i opuść na profil.
3. Śruby lekko, dokręcisz je w kroku 12.

| Śruby | Szt. | Podkładki |
|---|---|---|
| M5x14 od góry | 10 | 2 |
| M5x14 w środkowy słupek (Z2) | 2 | 2 |
| M5x14 z łbem kulistym ISO 7380 z boku (Z1, Z3), klucz 3 mm | 4 | 2 |

Zwykły łeb z boku nie zostawia miejsca na klucz: do przeciwnej ścianki jest 27,5 mm.

## Krok 6. Gantry
![](instrukcja/06_gantry.png)

**Uchwytów nie drukuj, dopóki nie zmierzysz belki.**

1. Prawy uchwyt przykręć do wózka na sztywno, lewy lekko: M3x16 z 2–3 podkładkami, **najwyżej 4 mm w wózek**.
2. Załóż rolki, wsuń belkę i ustaw ją równo między ściankami gniazd.
3. Przesuń gantry kilka razy na całej długości i dopiero wtedy dokręć lewy uchwyt.

## Krok 7. FL
![](instrukcja/07_FL.png)

1. Koło na wał **piastą do silnika**. Dalsza krawędź koła 22,5 mm od czoła silnika. Dokręć wkręty teraz, potem nie ma dostępu. Tak samo dla wszystkich czterech silników.
2. Silnik do FL: M3x12 z podkładką, 4 szt.
3. Przyłóż FL z lewej, 33 mm za miejscem docelowym, i przesuń do przodu. Pod stopkę daj 1 mm podkładek.

## Krok 8. T22
![](instrukcja/08_t022.png)

1. Na stole skręć rolkę z osią M5x40. Między widełkami jest 17,3 mm: rolka 12, dwie podkładki 1 mm i ok. 3 mm regulacji.
2. Wsuń T22 od środka. Od góry 2 × M5x14 z 1 podkładką, w słupek 1 × M5x16 z łbem kulistym.

## Krok 9. FR, T23, silnik FR
![](instrukcja/09_FR.png)

Kolejność jest ważna, bo części się zasłaniają:

1. FR bez silnika: z prawej, 30 mm wyżej, opuść.
2. T23 z rolką od środka. **Szparę przy słupku wypełnij podkładkami**, inaczej T23 ugina się pięć razy bardziej.
3. Silnik FR z kołem od środka, 4 × M3x12 od dołu.

| Śruby | Szt. | Podkładki |
|---|---|---|
| FR z zewnątrz, M5x14 | 3 | 2 |
| FR od środka, M5x20 | 2 | 4 |
| T23 w słupek, M5x12 | 2 | 1 |
| T23 w profil Y, M5x14 | 1 | 2 |

## Krok 10. Górne łożyska Z
![](instrukcja/10_lozyska_Z.png)

Wsuwaj od środka. Prawe (Z3) dopiero po T23, bo by je zablokowało. Dokręć lekko.

## Krok 11. Ramiona Z
![](instrukcja/11_ramiona_Z.png)

1. Wklej kołki Ø5×20 w rowki ramion.
2. Nakrętki Tr8: M5x30 z nakrętką, z przodu 1 podkładka, z tyłu 2.
3. Ramię do wózka: M3x10 z 2 podkładkami, 4 szt. Dłuższa śruba uszkodzi wózek.

## Krok 12. Śruby Tr8 i sprzęgła
![](instrukcja/12_sruby_Tr8.png)

1. Wsuń śrubę od góry przez łożysko i wkręć w nakrętkę. Potrzebujesz 41 cm wolnego miejsca nad łożyskiem.
2. Załóż sprzęgło. **Koniec śruby ma stać na wale silnika**, sprzęgło nie niesie stołu.
3. Zjedź ramieniem na dół i dokręć mocowanie silnika. Wjedź na górę i dokręć łożysko. Śruba nie może się wyginać.
4. Koniec śruby wystaje ok. 1 mm nad łożysko.

## Krok 13. Nóżki
![](instrukcja/13_nozki.png)

1. Połóż ramę na boku.
2. Śrubę M5x45 włóż od spodu w `nozka_dolna` i zablokuj nakrętką od góry. Wklej wkładkę: guma 3 mm albo TPU 5 mm, 100% wypełnienia.
3. W `nozka_gorna` wciśnij nakrętkę M5. Przykręć ją 4 × M5x16 z 2 podkładkami.
4. Na śrubę nakręć drugą nakrętkę (kontrę) i wkręć stopę.
5. Wypoziomuj trzema nóżkami, czwartą doprowadź do styku. Dokręć kontry. Zakres ok. 10 mm.

## Krok 14. Tylne wsporniki
![](instrukcja/14_RL_wsporniki.png)

1. **Najpierw wciśnij nakrętki M5 od spodu:** po 2 w każdy wspornik. W nie wchodzą śruby blokady.
2. Przykręć RL Z i RL W, potem RR Z i RR W: razem 16 × M5x14 z 2 podkładkami. Dociskaj najpierw do profilu Y.

## Krok 15. Sanie z silnikiem
![](instrukcja/15_sanie.png)

1. Wciśnij nakrętki M5 naciągu w sanie. Przykręć silnik z kołem: M3x12, 4 szt.
2. Wsuń sanie od przodu. Strzałka pokazuje przód.
3. Od góry 4 × M5x35 z podkładką (blokada), od tyłu 2 × M5x45 (naciąg). Na razie luźno, wskaźnik na 0.
4. Prawa strona (RR) tak samo.

## Krok 16. Krańcówki i zderzaki
![](instrukcja/16_krancowki.png)

1. Uchwyt XY: 2 × M5x14 z 2 podkładkami w bok lewego profilu Y.
2. Krańcówki: M2,5x16 z nakrętką, po 2.
3. Cztery `zderzak_tyl_TPU` przyklej przy tylnych wspornikach.
4. Prowadnica wiązki na górnej tylnej belce: 2 × M5x12, 1 podkładka.

## Krok 17. Stół
![](instrukcja/17_stol.png)

1. Skręć ramę stołu narożnikami `Z_naroznik_stolu` na płaskim blacie: 8 × M5x12 z podkładką.
2. Wklej kule w `Z_kula_*`. Przykręć je do ramy: po 1 × M5x12, a z drugiej strony szpilka docisku (krok 18).
3. Opuść ramę z góry na trzy ramiona. Ma leżeć bez kołysania.
4. Płyta grzewcza: 4 śruby M3 ze sprężynami. Tulejkę `tulejka_stolu` daj tylko w lewym przednim narożniku.

## Krok 18. Docisk stołu
![](instrukcja/18_docisk.png)

1. **Przed opuszczeniem ramy:** szpilkę 65 mm wkręć w nakrętkę T na 4,5 mm i zablokuj podkładką i nakrętką w `Z_kula_*`.
2. Po opuszczeniu ramy szpilka przechodzi przez ramię. Od dołu: sprężyna, podkładka, nakrętka samohamowna.
3. Ściśnij sprężynę na wadze do **4 kg** i zmierz jej długość. Na taką długość ustaw wszystkie trzy.
4. Szpilka M5 pasuje do sprężyny z otworem min. 5,5 mm. Do zielonej sprężyny narzędziowej 10×25 użyj M4 i ściśnij ją do 21 mm.

## Krok 19. Głowica
![](instrukcja/19_glowica.png)

Najpierw przykręć dociski paska (M3x8 z łbem kulistym, 4 na docisk), potem dmuchawy. Mocowania głowicy i BLTouch zostają bez zmian.

## Krok 20. Płaskowniki
![](instrukcja/20_plaskowniki.png)

Płaskownik stalowy 20×3, otwory Ø5,5. **Zmierz rozstaw na gotowej ramie, zanim wywiercisz drugi otwór.**

| Płaskownik | Długość | Rozstaw otworów | Podkładki |
|---|---|---|---|
| Lewy, przy ramie | 679 mm | 659 mm | 4 pod łbem |
| Lewy, na dystansie | 679 mm | 659 mm | 3 pod płaskownikiem, 1 pod łbem |
| Prawy, przy ramie | 679 mm | 659 mm | 4 pod łbem |
| Prawy, na dystansie | 653 mm | 633 mm | 3 pod płaskownikiem, 1 pod łbem |
| Tył | 679 mm | 659 mm | 4 pod łbem |

- Otwory: 30 mm od dołu ramy i 448 mm u góry. Prawy na dystansie ma przedni otwór na 405 mm, bo wyżej jest FR.
- **Tylny:** od lewego słupka na dole do prawego u góry. Rogi zetnij równo z krawędzią słupka, inaczej zahaczą o płaskowniki boczne.
- Załóż `zasilacz_dystans_20` (krok 22) przed tylnym płaskownikiem.
- Dokręcaj, gdy przekątne ramy się zgadzają. Płaskownik utrwala też krzywiznę.

## Krok 21. Pętla kabli stołu
![](instrukcja/21_petla_stolu.png)

Oba uchwyty: 2 × M5x12 z 2 podkładkami. Ruchoma część kabli ma 350 mm. Przejedź ręką całe Z.

## Krok 22. Uchwyty elektroniki
![](instrukcja/22_elektronika_uchwyty.png)

| Część | Śruby | Podkładki |
|---|---|---|
| OCTOPUS | 4 × M5x12 | 2 |
| PI | 2 × M5x12 | 2 |
| 5V | 2 × M5x14 | 1 pod łbem, 3 pod półką |
| Zasilacz 24 V, PSU P | 2 × M5x14 | 1 |
| Zasilacz 24 V, PSU L przez dystans | 2 × M5x30 | 1 |
| Zasilacz 48 V, PSU P | 2 × M5x20 | 4 pod łbem, 3 pod uchwytem |
| Zasilacz 48 V, PSU L przez dystans | 2 × M5x35 | 3 pod łbem, 3 pod uchwytem |

Trzy podkładki pod uchwytem robią 3 mm miejsca na tylny płaskownik.

## Krok 23. Elektronika i kable
![](instrukcja/23_elektronika.png)

- Zasilacz stoi na półce uchwytu i trzyma go taśma lub rzep 20 mm. Nie zasłoń jego wentylatora.
- Octopus: 4 × M3x8 w tulejki. Pi: 4 × M2,5x10. Płyta wentylatorów: 4 × M5x16 w nakrętki wsunięte w słupki tacy.
- **Zmierz rezystancję zimnej grzałki stołu.** Poniżej 2,4 Ω potrzebny jest zewnętrzny moduł MOSFET i bezpiecznik 15 A, bo wyjście płyty ma 10 A.
- Zworki 48 V sprawdź przed włączeniem: tylko gniazda 1, 2, 4 i 9.
- **230 V:** zleć elektrykowi albo zrób zgodnie z przepisami. PE do zasilaczy, ramy i płyty stołu.
- Lista wiązek i długości: `raport/ETAP_8_kable_elektronika.md`.

## Krok 24. Paski
![](instrukcja/24_paski.png)

| Pętla | Wysokość środka paska | Droga |
|---|---|---|
| **A, dolna** | ok. 516 mm | zacisk → rolka tył-lewa → RL → T22 → FR → rolka przód-prawa → zacisk |
| **B, górna** | ok. 533 mm | zacisk → rolka tył-prawa → RR → T23 → FL → rolka przód-lewa → zacisk |

- **Zęby** są po stronie kół silników, T22, T23 i przednich rolek gantry. **Grzbiet** opiera się o tylne rolki gantry. W zacisku zęby patrzą do przodu.
- **Sprawdź u siebie rolki gantry.** W modelu tylne rolki są zębate, a przednie gładkie, czyli odwrotnie, niż wynika z biegu paska. Nie wiem, jak jest na maszynie. Jeśli tak samo, przy okazji wymiany załóż gładką z tyłu, a zębatą z przodu, o ile pasują szerokością i średnicą.
- Pasek ma biec na jednej wysokości ±0,3 mm. Koryguj podkładkami rolek T22 i T23.
- Odcinek od koła do gantry ma być równoległy do szyny: odległość z przodu i z tyłu różni się najwyżej o 0,3 mm. Silnik ma ±2 mm luzu w X.
- Zakładanie końców: rozdział S3. Potem naciąg: rozdział S1.

## Krok 25. Pierwsze uruchomienie
Trzymaj rękę na wyłączniku.

1. Przesuń gantry i stół ręką do końców. Nic nie może ocierać.
2. `QUERY_ENDSTOPS`: naciśnij każdą krańcówkę palcem.
3. `BLTOUCH_DEBUG COMMAND=pin_down`, potem `pin_up`, potem `QUERY_PROBE`.
4. Kierunki, **z paskami zdjętymi z kół**: `STEPPER_BUZZ` dla każdego silnika. Oba silniki jednej pętli (RL i FR, RR i FL) kręcą się w tę samą stronę, patrząc z góry.
5. Po bazowaniu sprawdź `DUMP_TMC`: prąd czterech silników XY ma być jednakowy.
6. Ruch o 10 mm przy 20 mm/s, potem bazowanie Y i X.
7. Poziomowanie: rozdział S7. Zmiany w `printer.cfg`: `printer_cfg_propozycje.txt`.

**Limity na start:** `max_accel` 3000, `max_velocity` 300, `square_corner_velocity` 5. Input shaper zmierz na docelowych nóżkach i z płaskownikami.

# Część 2. Serwis

## S1. Naciąg pasków
![](instrukcja/S1_naciag.png)

Jeden klucz 4 mm, nic nie zdejmujesz.

1. Poluzuj o pół obrotu 4 śruby blokady od góry.
2. Dokręcaj obie śruby naciągu od tyłu po równo, po ćwierć obrotu.
3. Szarpnij **przedni poprzeczny odcinek** paska (507 mm w pętli A, 512 mm w pętli B) i zmierz częstotliwość: **50 Hz**. Sanie RL napinają pętlę A, RR pętlę B.
4. Obie pętle mają się różnić najwyżej o 1 Hz. Powyżej 55 Hz nie napinaj.
5. Dokręć blokadę i zmierz jeszcze raz.

**Z przyszłą pleksą:** śruby naciągu są nad tylną środkową belką, w górnym polu tyłu. Zostaw tam zdejmowany panel albo 4 otwory Ø10: X ok. −38, 26, 480 i 544 mm od osi lewego słupka, wysokość ok. 539 mm (RL) i 556 mm (RR). Otwory przy −38 i 544 wypadają poza ramą, więc trafiają w nakładkę przy silniku. Do blokady potrzebna jest zdejmowana góra komory.

![](instrukcja/S2_podzialka.png)

**Podziałka:** rowek na saniach pokazuje, o ile mm je przesunąłeś. Kreski parzyste (0, 2, 4, 6, 8) są u góry, nieparzyste niżej. Zapisz odczyt obu stron po udanym naciągu. Do miejsca, w którym pasek trzyma częstotliwość, wrócisz wtedy bez zgadywania. Jeśli kończy się skala, skróć pasek w zacisku.

## S3. Wymiana paska
![](instrukcja/S3_klin_paska.png)

1. Zapisz podziałkę, poluzuj blokadę, wykręć śruby naciągu i dosuń sanie do 0.
2. Przetnij opaski 2,5 mm i wysuń kliny na boki. Pasek jest wolny. Głowica i dociski zostają.
3. Nowy pasek sklej taśmą ze starym koniec do końca i przeciągnij całą pętlę. Zęby jak w kroku 24.
4. Włóż koniec paska zębami w rowki docisku, wsuń klin za pasek, zaciągnij opaskę wokół klina i paska.
5. Ustaw naciąg (S1), potem zmierz input shaper od nowa.

## S4. Wymiana rolki
![](instrukcja/S4_rolka_T23.png)

- **T23:** poluzuj pasek. Wykręć oś M5x40 od góry krótkim ramieniem klucza i wyjmij rolkę. Nad osią jest ok. 45 mm miejsca.
- **T22:** odkręć 3 śruby, wyjmij blok do środka i wymień rolkę na stole.
- **Rolki gantry:** poluzuj pasek i wyjmij oś rolki z uchwytu.
- Zapamiętaj kolejność podkładek, bo ustawia wysokość paska.

## S5. Wymiana silnika
![](instrukcja/S5_silnik_FR.png)

Zawsze najpierw wyłącz zasilanie, odłącz przewód i poluzuj pasek.

| Silnik | Co odkręcić |
|---|---|
| FR | 4 × M3 od dołu, silnik wychodzi do środka |
| FL | T22 (3 śruby), potem 4 × M3 od dołu |
| RL, RR | 4 śruby blokady i 2 naciągu, sanie wychodzą do przodu razem z silnikiem |
| Z1, Z2, Z3 | sprzęgło, śruby mocowania, silnik wychodzi razem z mocowaniem do środka |

Koło na nowym wale ustaw jak w kroku 7.

## S6. Elektronika
![](instrukcja/S6_plyta_wentylatorow.png)

- Wyłącz zasilanie i odczekaj, aż zgasną diody.
- Płyta wentylatorów: 4 × M5x16. Zdejmujesz ją bez odpinania sterowników. Zostaw zapas przewodu wentylatorów.
- Karta SD w Pi jest od lewej strony drukarki, USB od środka.
- Bezpieczniki daj obok zasilaczy, w zasięgu ręki od tyłu.

## S7. Poziomowanie stołu
1. Rama stołu leży na trzech kulach bez kołysania.
2. Płyta: trzy śruby M3 ściśnij o ok. 1/3 sprężyny, czwartą podprowadź do styku. Różnica wysokości nad ramą najwyżej 0,3 mm.
3. `PROBE_CALIBRATE`, `Z_TILT_ADJUST`, `BED_MESH_CALIBRATE` 7×7.
4. **Duże wydruki:** nagrzej stół i czekaj 15–20 min. Potem bazowanie, `Z_TILT_ADJUST`, ponowne bazowanie Z i siatka na gorąco.
5. Jeśli `Z_TILT_ADJUST` nie schodzi poniżej 0,025 mm: sprawdź kule, docisk i kolejność silników w `printer.cfg` (przód-lewy, tył, przód-prawy).

## S8. Przegląd
| Kiedy | Co sprawdzić |
|---|---|
| Po dobie i po 5 h druku | wszystkie M5 w wydrukach, blokada sań, naciąg |
| Co 50 h | naciąg 50 Hz, odczyt podziałki, wkręty kół |
| Co 100 h | luz wałów silników XY: porusz kołem na boki, nie może stukać; rolki; pył z paska |
| Co 200 h | trzy sprężyny docisku tej samej długości, smar w wózkach i na śrubach Tr8 |
| Po każdej zmianie mechaniki | input shaper od nowa |

Terminy to moja propozycja, nie dane producentów.

| Objaw | Najpierw sprawdź |
|---|---|
| Fala na ścianie co 2 mm | koła, rolki T22 i T23, wysokość paska |
| Warstwa przesunięta | wkręty kół, naciąg, prąd silników |
| Echo przy rogach | naciąg, płaskowniki, nowy pomiar input shapera |
| Nierówna pierwsza warstwa | docisk stołu, kule, siatka zrobiona na zimno |

# Część 3. Listy

## Śruby M5
Łeb walcowy DIN 912, klucz 4 mm.

| Śruba | Potrzeba | Kup z zapasem | Gdzie |
|---|---|---|---|
| M5x12 | 35 | 40 | T23 2, kule 3, narożniki stołu 8, prowadnica 2, płaskowniki 10, taca 4, Pi 2, pętla stołu 4 |
| M5x14 | 48 | 55 | RL i RR 16, FR 3, T23 1, FL 2, T22 2, silniki Z 12, łożyska Z 6, krańcówki 2, zasilacz 24 V 2, półka 5 V 2 |
| M5x14 ISO 7380 | 4 | 6 | Z1 i Z3 z boku |
| M5x16 | 24 | 30 | FL 4, nóżki 16, płyta wentylatorów 4 |
| M5x16 ISO 7380 | 1 | 2 | T22 w słupek |
| M5x20 | 4 | 6 | FR 2, zasilacz 48 V 2 |
| M5x30 | 8 | 10 | nakrętki Tr8 6, zasilacz 24 V 2 |
| M5x35 | 10 | 12 | blokada sań 8, zasilacz 48 V 2 |
| M5x40 | 2 | 3 | osie T22 i T23 |
| M5x45 | 8 | 10 | naciąg 4, nóżki 4 |
| Nakrętka M5 | 35 | 45 | – |
| Nakrętka M5 samohamowna | 3 | 4 | docisk stołu |
| Nakrętka T M5, obrotowa | 119 | 130 | – |
| Podkładka M5, 1 mm | ok. 280 | 300 | – |

Bez śrub samych kątowników ramy: użyj obecnych. Do przyrządów użyj tych samych śrub i nakrętek T, zanim trafią do części.

M5x14 z łbem walcowym bywa trudniej dostępna. Zamiennik: M5x16 i **2 podkładki więcej**.

## Wyjątki od M5
| Śruba | Szt. | Dlaczego |
|---|---|---|
| M3x12 | 16 | gwint silników XY |
| M3x10 | 24 | silniki Z 12, wózki Z 12 (gwint 4 mm) |
| M3 do szyn | obecne | otwory szyn MGN |
| M3x16 | 4 | lewy uchwyt gantry na wózku; prawy: obecne śruby |
| M3x8 ISO 7380 | 8 | tulejki w płycie głowicy |
| M3x16 z niskim łbem | 2 | zderzaki przednie |
| M2,5x16 | 4 | krańcówki |
| M3x8, M2,5x10 | 4 + 4 | Octopus i Raspberry Pi |
| M3x16 lub M3x18 | 12–16 | wentylatory 4010 |
| Pręt M4 zamiast M5 | 3 | tylko przy zielonej sprężynie docisku |

## Pozostałe zakupy
3 × śruba Tr8x8 400 mm, 3 × łożysko 608, 3 × kula Ø10, 6 × kołek Ø5×20, 3 × sprężyna Ø10×25, pręt gwintowany, 5 × płaskownik 20×3 po 1 m, guma 3 mm albo TPU, filament ASA ok. 3,3 kg. Pełna lista: `LISTA_CZESCI.md`.

## Pliki do druku
ASA: warstwa 0,2 mm, pierwsza 0,15 mm, 6 obrysów, 7 warstw góra i dół, żyroid, brim 5–8 mm, zamknięta komora. **Pliki STL i 3MF są już ustawione do druku, nie obracaj ich.** Masa to pełna bryła jednej sztuki.

| Folder | Plik | Kod | Szt. | Wypełnienie | Leży na stole | Podpory | Masa |
|---|---|---|---|---|---|---|---|
| parts_v2 | FL_mocowanie | FL | 1 | 60% | górą w dół | małe | 73 g |
| parts_v2 | FR_mocowanie | FR | 1 | 100% | górą w dół | małe | 63 g |
| parts_v2 | t022_blok | T22 | 1 | 100% | na boku | **tak** | 43 g |
| parts_v2 | t023_blok | T23 | 1 | 100% | na boku | małe | 40 g |
| parts_v2 | RL_sanie, RR_sanie | RL, RR | po 1 | 60% | spodem | małe | 46 g |
| parts_v2 | RL_wspornik_zewn, RR_wspornik_zewn | RL Z, RR Z | po 1 | 60% | na boku | **tak** | 81, 77 g |
| parts_v2 | RL_wspornik_wewn, RR_wspornik_wewn | RL W, RR W | po 1 | 60% | na boku | małe | 51, 63 g |
| parts_v2 | uchwyt_gantry_lewy_v2, _prawy_v2 | – | po 1 | 70% | jak w pliku | **tak** | 63 g. **WSTRZYMANE do pomiaru belki** |
| os_Z | Z_silnik_lewy, _tyl, _prawy | Z1, Z2, Z3 | po 1 | 60% | górą w dół | małe | 251, 177, 251 g |
| os_Z | Z_lozysko_lewe, _tyl, _prawe | Z1, Z2, Z3 | po 1 | 60% | górą w dół | sprawdź | 59, 47, 59 g |
| os_Z | Z_kula_lewa, _prawa, _tyl | – | po 1 | 100% | płasko | małe | 10 g |
| os_Z | Z_naroznik_stolu | – | 4 | 60% | płasko | nie | 14 g |
| os_Z_400 | Z_ramie_lewe_400, _tyl_400, _prawe_400 | Z1, Z2, Z3 | po 1 | 100% | spodem | małe | 100, 142, 100 g |
| pasek_X | docisk_lewy, docisk_prawy | – | po 1 | 100%, warstwa 0,1–0,15 | płasko | nie | 2 g |
| pasek_X | klin_paska | – | 4 | 100%, warstwa 0,1–0,15 | na boku | nie | 1 g |
| krancowki | uchwyt_krancowek_XY | XY | 1 | 60% | na boku | **tak** | 45 g |
| elektronika | taca_Octopus_Max_EZ | OCTOPUS | 1 | 30% | tyłem | małe | 236 g |
| elektronika | wentylatory_4x4010 | FAN | 1 | 30% | płasko | nie | 60 g |
| elektronika | plytka_Raspberry_Pi4 | PI | 1 | 30% | płasko | nie | 47 g |
| elektronika | zasilacz_5V_polka | 5V | 1 | 40% | płasko | nie | 40 g |
| elektronika | zasilacz_wspornik_L, _P | PSU L, PSU P | po 2 | 60% | płasko | małe | 123 g |
| elektronika | zasilacz_dystans_20 | – | 2 | 60% | płasko | nie | 24 g |
| kable | stol_petla_staly, stol_petla_ruchomy, wiazka_glowica | – | po 1 | 60% | jak w pliku | małe | 15, 8, 7 g |
| kable | kotwa_opaski | – | 25 | 100% | jak w pliku | nie | 1 g |
| kable | oslona_rowka_200 | – | wg potrzeb | 100% | płasko | nie | 4 g |
| nozki | nozka_gorna | N | 4 | 60% | płasko | nie | 28 g |
| nozki | nozka_dolna | – | 4 | 60% | wąską stroną w dół | sprawdź | 17 g |
| nozki | nozka_wkladka_TPU | – | 4 | 100%, **TPU 95A** | płasko | nie | 7 g |
| dodatki | zderzak_przod | – | 2 | 100% | płasko | nie | 1 g |
| dodatki | zderzak_tyl_TPU | – | 4 | 100%, **TPU** | płasko | nie | – |
| dodatki | prowadnica_wiazki_PTFE | – | 1 | 60% | jak w pliku | nie | 20 g |
| dodatki | tulejka_stolu, plytka_ADXL | – | po 1 | 100% | płasko | nie | 1, 3 g |
| dodatki | podkladka_M5_0_4, _0_6, _1_0 | – | po 10 | 100% | płasko | nie | – |

**Najpierw, z dowolnego filamentu:** `dodatki/szablon_belki_lewy` i `_prawy`, a z folderu `przyrzady`: `narozny_3x90` ×4, `wysokosc_X_100.00` ×2, `wysokosc_Y_118.50` ×2, `siodlo_szyny` ×2, `rozstaw_szyn_A` i `_B`, `wzorzec_szyn_Z_400` ×1. Wypełnienie 40%.

**Opcjonalnie:** `elektronika/wentylatory_dystans_5` ×4 (wtedy M5x20 u góry i M5x25 na dole zamiast M5x16), `kable/przepust_polowka_*`, `kable/dystans_pleksi_15`, `zastrzaly` (złącza do ścinków 2020, z płaskownikami niepotrzebne).

**Nie drukuj:** niczego z folderu `nieaktualne` ani plików `oslona_230V_*_wzor`, dopóki nie znasz wymiarów zasilaczy.

