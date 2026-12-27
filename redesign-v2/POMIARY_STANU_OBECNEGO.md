# Pomiar obecnej drukarki (etap 14)

To samo co POMIARY_STANU_OBECNEGO.pdf. Arkusz do wpisania: POMIARY_formularz.csv albo POMIARY_formularz.pdf. Kropka ● = pomiar konieczny.

## Zanim zaczniesz

Zmierz drukarkę taką, jaka stoi teraz, ze starymi mocowaniami. Wartości wpisz do formularza i odeślij. Dopiero potem dopasuję cały projekt.

> **Teraz drukuj tylko płyty z folderu `druk/POMIARY`.** Wszystkie mocowania (PLA 2 do 12 i ASA) poczekają na projekt dopasowany do pomiarów.

**Kolejność**

1. Wydrukuj płytę POMIARY 1 (ok. 1 h 32 min, 43 g PLA). POMIARY 2 tylko, jeżeli nie masz szablonów belki z PLA 1.
2. Zrób zdjęcia F1 do F8 z listy na końcu, zanim cokolwiek odkręcisz.
3. Zmierz części A, B i D oraz M46 do M48 przy złożonej drukarce.
4. Zdejmij głowicę z wózka X i wyjmij belkę. Zmierz C i resztę E.
5. Zmierz drobne rzeczy z części F i G.
6. Odeślij jeden wypełniony formularz i zdjęcia F1 do F10.

**Formularz, wybierz jedno:** `POMIARY_formularz.csv` w Excelu albo wydrukowany `POMIARY_formularz.pdf`, wypełniony długopisem i sfotografowany. W Excelu pisz z **przecinkiem** (7,05), bo kropkę zamienia na datę.

**Kropka ● przy numerze oznacza pomiar konieczny.** Reszta jest pomocnicza. Czego nie da się zmierzyć, zostaw puste i napisz „brak”.

**Narzędzia:** suwmiarka z głębokościomierzem, miara stalowa 1 m, śruba M3, klucze imbusowe 2,5 / 3 / 4 mm, miernik do grzałki, telefon do zdjęć.

**Jak mierzyć**

- Wyłącz drukarkę, wyjmij wtyczkę i poczekaj, aż dysza i stół ostygną.
- Milimetry, jedno miejsce po przecinku. Suwmiarką podaj dwa miejsca.
- Długości ponad 150 mm mierz miarą stalową. Zahacz ją od kreski 100 mm i odejmij 100, bo zaczep na końcu ma luz.
- Każdy pomiar konieczny zrób dwa razy. Różnica ponad 0,3 mm: zmierz trzeci raz.
- Lewa i prawa strona: patrzysz od przodu drukarki.
- Rozstaw otworów: zmierz od lewej krawędzi jednego do lewej krawędzi drugiego. Wtedy średnica się skraca.

## Dwa wydruki do pomiaru

Ustawienia są wpisane: P2S, dysza 0,4 mm, stół Textured PEI, zwykły PLA, bez podpór. Otwórz `.3mf` w Bambu Studio, przypisz szpulę PLA, potnij i drukuj. Pliki `.gcode.3mf` są już pocięte.

![](instrukcja/druk/P1_1.png)
![](instrukcja/druk/P2_1.png)

| Płyta | Zawartość | Czas | Filament |
|---|---|---|---|
| **POMIARY 1** Małe przyrządy | linijka od zera, sprawdzian rolek, sprawdzian rowka, 4 szablony wózków | 1 h 32 min | 43 g |
| **POMIARY 2** Szablony belki | szablon lewy i prawy | 11 min | 4 g |

POMIARY 2 to te same szablony co dawna płyta PLA 1. Jeżeli masz je już wydrukowane, użyj ich.

**Sprawdź wydruki, zanim zaczniesz**

Usuń nitki i „stopę słonia” z krawędzi, które dotykają części. Potem zmierz suwmiarką. Różnicę przeliczę, nie drukuj ponownie.

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M0a** | Linijka od zera: długość całkowita | suwmiarka | 130,0 | mm |
| **M0b** ● | Szablon belki lewy: od rantu do kreski na końcu | suwmiarka | 50,0 | mm |
| **M0c** ● | Szablon belki prawy: od rantu do kreski na końcu | suwmiarka | 50,0 | mm |

| Przyrząd | Do pomiaru |
|---|---|
| Sprawdzian rowka | M8 |
| Szablony wózków 25x25, 25x20, 20x20, 15x16 | M15, M41, M60 |
| Szablony belki, lewy i prawy | M23, M24 |
| Linijka od zera | M30, M32 |
| Sprawdzian rolek | M33 |

## Które przyrządy pasują przy starych mocowaniach

Większość przyrządów zaprojektowałem do **składania nowej ramy**, z szynami Y na górze profili. Teraz szyny są na boku, więc części z nich nie da się przyłożyć.

| Przyrząd | Teraz? | Dlaczego i co zamiast |
|---|---|---|
| Szablony belki | **tak, po wyjęciu belki** | rant opiera się o koniec belki, a ten siedzi w starym mocowaniu |
| Linijka od zera, sprawdziany, szablony wózków | **tak** | zrobione do tego pomiaru |
| Narożnik ramy 3x90 | tylko przy pustym narożniku | w narożnikach przeszkadzają stare mocowania i kątowniki. Zamiast tego przekątne M4 i M5 |
| Wzorzec wysokości X 100,00 | możliwy, niepotrzebny | ten sam wymiar mierzysz suwmiarką w M6 |
| Wzorzec wysokości Y 118,50 | **nie** | to wysokość z nowego projektu, teraz prześwit ma ok. 100 mm |
| Siodło szyny | **nie** | wymaga szyny leżącej na górze profilu |
| Listwy rozstawu szyn A i B | **nie** | widełki wchodzą na szyny od góry. Zamiast tego M17 |
| Wzorzec końca szyny Y 31,5 | **nie** | działa z szyną na górze. Zamiast tego M13 |
| Wzorzec słupka 205,2 | możliwy, niepotrzebny | wystarczy miara w M7 |
| Wzorzec kuli, szyn Z, przymiar koła, szablon tulei | **nie** | należą do nowych części |

Narożników, siodeł i listew **nie drukuj teraz**. Przydadzą się przy skręcaniu ramy, a ich wymiary mogą się zmienić po Twoich pomiarach.

## A. Rama: długości

Mierz po zewnętrznych ściankach profili. Rysunek pokazuje wymiary u góry, te same powtórz na dole.

![](instrukcja/pom_01_rama.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M1a** | Długość słupka lewego przedniego | miara | 620,0 | mm |
| **M1b** | Długość słupka prawego przedniego | miara | 620,0 | mm |
| **M1c** | Długość słupka lewego tylnego | miara | 620,0 | mm |
| **M1d** | Długość słupka prawego tylnego | miara | 620,0 | mm |
| **M2a** ● | Szerokość ramy, przód, góra | miara | 530,0 | mm |
| **M2b** ● | Szerokość ramy, tył, góra | miara | 530,0 | mm |
| **M2c** | Szerokość ramy, przód, dół | miara | 530,0 | mm |
| **M2d** | Szerokość ramy, tył, dół | miara | 530,0 | mm |
| **M3a** ● | Głębokość ramy, lewy bok, góra | miara | 530,0 | mm |
| **M3b** ● | Głębokość ramy, prawy bok, góra | miara | 530,0 | mm |
| **M3c** | Głębokość ramy, lewy bok, dół | miara | 530,0 | mm |
| **M3d** | Głębokość ramy, prawy bok, dół | miara | 530,0 | mm |



## A. Rama: przekątne

Dwie przekątne tej samej ściany mają być równe. Różnica do 1 mm jest dobra, większa oznacza skręconą ramę. Dotykaj miarą zewnętrznych naroży słupków.

![](instrukcja/pom_02_przekatne.png)
![](instrukcja/pom_02_boki.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M4a** ● | Przekątna góry: lewy przód do prawy tył | miara | 749,5 | mm |
| **M4b** ● | Przekątna góry: prawy przód do lewy tył | miara | 749,5 | mm |
| **M4c** | Przekątna dołu: lewy przód do prawy tył | miara | 749,5 | mm |
| **M4d** | Przekątna dołu: prawy przód do lewy tył | miara | 749,5 | mm |
| **M5a** | Przekątna przodu: lewy dół do prawa góra | miara | 815,7 | mm |
| **M5b** | Przekątna przodu: prawy dół do lewa góra | miara | 815,7 | mm |
| **M5c** | Przekątna lewego boku: przód dół do tył góra | miara | 815,7 | mm |
| **M5d** | Przekątna lewego boku: tył dół do przód góra | miara | 815,7 | mm |

Jeżeli do przekątnej nie da się dojść, bo przeszkadza stół albo głowica, wpisz „brak”. Najważniejsze są dwie przekątne góry.

## A. Rama: wysokość profili środkowych

Zmierz suwmiarką odstęp między **górną ścianką** profilu środkowego a **dolną ścianką** profilu górnego. Suwmiarka musi stać pionowo.

![](instrukcja/pom_03_przeswit.png)
![](instrukcja/pom_03_slupek.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M6a** ● | Prześwit profil środkowy do górnego, lewy bok, przy przednim słupku | suwmiarka | 100,0 | mm |
| **M6b** ● | Prześwit, lewy bok, przy tylnym słupku | suwmiarka | 100,0 | mm |
| **M6c** ● | Prześwit, prawy bok, przy przednim słupku | suwmiarka | 100,0 | mm |
| **M6d** ● | Prześwit, prawy bok, przy tylnym słupku | suwmiarka | 100,0 | mm |
| **M6e** | Prześwit, przód, w połowie długości | suwmiarka | 99,9 | mm |
| **M6f** | Prześwit, tył, w połowie długości | suwmiarka | 100,9 | mm |
| **M7a** | Od lewego tylnego słupka do środkowego słupka z tyłu | miara | 205,2 | mm |
| **M7b** | Długość środkowego słupka z tyłu | miara | 500,0 | mm |



## A. Rama: głębokość rowka

Wkładaj kolejne języki sprawdzianu w pusty rowek słupka, od 5,0 do 6,5. Wpisz **najdłuższy język, przy którym ramiona przyrządu dotykają profilu**. Sprawdź głębokościomierzem suwmiarki.

![](instrukcja/pom_04_rowek.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M8** ● | Głębokość rowka profilu | sprawdzian rowka | 5,5 albo 6,5 | mm |

Od tego wymiaru zależy, jakie nakrętki T i jak długie śruby M5 wejdą do profilu.

## B. Szyna Y

W modelu szyna leży na **wewnętrznej, bocznej** ściance profilu środkowego. Jeżeli u Ciebie jest inaczej, opisz to w M10 i zrób zdjęcie.

![](instrukcja/pom_05_szyna.png)

![](instrukcja/pom_05_otwory.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M10** ● | Na której ściance profilu leży szyna Y (wewnętrzna / góra / inna) | wzrok | wewnętrzna | słowo |
| **M11** ● | Szerokość szyny Y | suwmiarka | 15,0 | mm |
| **M12** | Długość szyny Y | miara | 400 | mm |
| **M13a** | Od tylnego słupka do końca lewej szyny | suwmiarka | 32,8 | mm |
| **M13b** | Od tylnego słupka do końca prawej szyny | suwmiarka | 30,1 | mm |
| **M14a** ● | Od przedniego końca szyny do środka pierwszego otworu | suwmiarka | 25,0 w modelu, 20,0 w projekcie | mm |
| **M14b** ● | Od tylnego końca szyny do środka pierwszego otworu | suwmiarka | 15,0 w modelu, 20,0 w projekcie | mm |
| **M14c** | Rozstaw otworów szyny | suwmiarka | 40,0 | mm |

M14: model ma 25 mm z przodu i 15 mm z tyłu, a nowy projekt zakłada po 20 mm. Ten pomiar rozstrzygnie.

## B. Wózek Y: rozstaw śrub i długość

Przykładaj szablony do łbów czterech śrub, które trzymają stare mocowanie na wózku. Właściwy szablon wchodzi na wszystkie cztery łby naraz. Na szablonie pierwsza liczba to rozstaw w poprzek szyny, druga wzdłuż niej.

![](instrukcja/pom_06_wozek.png)

![](instrukcja/pom_06_dlugosc.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M15a** ● | Wózek Y: rozstaw śrub wzdłuż szyny | szablon wózka | 25,0 (MGN15H) albo 20,0 (MGN15C) | mm |
| **M15b** ● | Wózek Y: rozstaw śrub w poprzek szyny | szablon wózka | 25,0 | mm |
| **M16** ● | Wózek Y: długość całkowita | suwmiarka | 58,8 (MGN15H) albo 42,1 (MGN15C) | mm |

**Łby schowane w mocowaniu:** zmierz suwmiarką od lewej krawędzi jednego łba do lewej krawędzi drugiego. Bez dojścia do śrub sprawdź samą długość wózka M16: ok. 59 mm to MGN15H, ok. 42 mm to MGN15C.

## B. Odległość między wózkami

Zmierz między płaskimi ściankami wózków, do których przykręcone są mocowania gantry. Raz z wózkami z przodu, raz z tyłu. Różnica pokaże, czy szyny są równoległe.

![](instrukcja/pom_07_wozki.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M17a** ● | Odległość między ściankami wózków lewym i prawym, wózki z przodu | miara | 457 | mm |
| **M17b** ● | Odległość między ściankami wózków, wózki z tyłu | miara | 457 | mm |

**Gdy ścianki zasłaniają mocowania:** zmierz między bocznymi ściankami profili środkowych i odejmij z każdej strony wysokość wózka nad profilem (16 mm w modelu). Zapisz w uwagach, że to pomiar pośredni.

## Wyjęcie głowicy i belki

Końce belki siedzą w starych mocowaniach. Otworów nie da się pewnie zmierzyć bez jej wyjęcia, a od nich zależy cały nowy uchwyt gantry. To jedyny demontaż w tej instrukcji.

1. Najpierw zmierz **część D** oraz **M46 do M48** i zrób zdjęcia F1 do F8.
2. Podeprzyj głowicę, na przykład kartonem położonym na stole.
3. Zluzuj napięcie pasków. Oznacz oba paski taśmą: „dolny” i „górny”.
4. Wyjmij końce pasków z zacisków przy głowicy.
5. Odkręć 4 śruby M3, które trzymają płytę głowicy na wózku X. Odłóż głowicę na podparcie, przewodów nie odpinaj.
6. Odkręć śruby przechodzące przez belkę w obu mocowaniach.
7. Wysuń belkę razem z szyną X. Gdy nie wychodzi, odkręć jedno mocowanie od wózka Y (4 śruby M3).

> **Nie zsuwaj wózków z szyn.** Mogą z nich wypaść kulki. Końce szyn zabezpiecz opaską zaciskową albo taśmą. **Nie wierć i nie przycinaj belki.**

**Bez wyjmowania belki** da się zmierzyć tylko w przybliżeniu: rozstaw łbów śrub z lewej i z prawej strony (M26) i widoczny odcinek między mocowaniami. Wpisz te wartości z dopiskiem „przybliżone”. Na ich podstawie nie zrobię jeszcze ostatecznych uchwytów.

Po pomiarze możesz złożyć wszystko z powrotem w odwrotnej kolejności.

## C. Belka: długość i rozstaw otworów

**To najważniejszy pomiar.** W modelu belka ma 500 mm, a w wiadomości podałeś 400 mm. Między wózkami na bokach profili jest ok. 457 mm: belka 400 mm zmieści się między nimi, belka 500 mm nie.

![](instrukcja/pom_08_belka.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M20** ● | Gdzie na belce leży szyna X (przód / góra / inna) | wzrok | przód w modelu, góra w pracy | słowo |
| **M21** ● | Długość belki karbonowej | miara | 500 w modelu, 400 w Twojej wiadomości | mm |
| **M26** ● | Rozstaw otworów skrajnych, lewy 1 do prawy 1 | miara | 485,6 (dla belki 500) | mm |

![](instrukcja/pom_08_koniec.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M22a** ● | Belka: wysokość przekroju | suwmiarka | 20,0 | mm |
| **M22b** ● | Belka: szerokość przekroju (przód do tyłu) | suwmiarka | 20,0 | mm |
| **M22c** | Belka: grubość ścianki na końcu | suwmiarka | 2,0 (szacunek) | mm |
| **M25** ● | Średnica otworów w belce | suwmiarka | 5,0 do 6,0 | mm |
| **M27** ● | Od przedniej ścianki belki do środka otworów | suwmiarka | 8,5 | mm |



## C. Belka: otwory, szablon

Szablon lewy przyłóż do lewego końca, prawy do prawego. Wysoki rant dociśnij do **czoła belki**, a długi rant do jej **przedniego boku**. Otwór widać w okienku z podziałką co 1 mm: długie kreski są co 10 mm. Osobne długie nacięcia pokazują otwory z modelu.

![](instrukcja/pom_09_szablon.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M23a** ● | Od lewego końca belki do środka otworu 1 | szablon belki L | 7,05 | mm |
| **M23b** ● | Od lewego końca belki do środka otworu 2 | szablon belki L | 20,05 | mm |
| **M24a** ● | Od prawego końca belki do środka otworu 1 | szablon belki P | 7,35 | mm |
| **M24b** ● | Od prawego końca belki do środka otworu 2 | szablon belki P | 20,35 | mm |

Odczytaj lewą i prawą krawędź otworu. Środek to ich suma podzielona przez 2. Potem sprawdź suwmiarką: od czoła belki do bliższej krawędzi otworu plus połowa średnicy M25. Wpisz wartość z suwmiarki.

Nacięcie z modelu wypada na środku otworu: belka jest zgodna z modelem.

## D. Wysokości: linijka od zera

Połóż półkę linijki na **górze profilu środkowego** (bocznego). Ząbek pod półką ma dotykać boku profilu. Ścianka z podziałką stoi wtedy 20 mm od profilu i omija szynę. Patrz prostopadle do podziałki.

![](instrukcja/pom_10_linijka.png)

![](instrukcja/pom_10_odczyt.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M30a** | Spód belki nad górą profilu, lewa strona (niżej: minus) | linijka od zera | nieznane | mm |
| **M30b** | Spód belki nad górą profilu, prawa strona | linijka od zera | nieznane | mm |
| **M31** | Przesunięcie środka belki względem środka wózka (przód: minus) | suwmiarka | +1,6 | mm |
| **M32a** | Środek dolnego paska od góry profilu (niżej: minus) | linijka od zera | około −41 | mm |
| **M32b** | Środek górnego paska od góry profilu | linijka od zera | około −10 | mm |

Wysokość ponad profilem wpisz z plusem, poniżej z minusem. Środek paska to średnia z jego górnej i dolnej krawędzi. Rysunek jest poglądowy: u Ciebie belka i paski mogą być wyżej albo niżej.

## D. Rolki na gantry

Włóż sprawdzian między kołnierze rolki, od strony bez paska. **Najmniejsza szczelina, która wchodzi do dna, to średnica.** Zacznij od 12. Przy każdej rolce zapisz też, czy pod paskiem ma zęby.

![](instrukcja/pom_11_sprawdzian.png)

![](instrukcja/pom_11_rolki.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M33a** ● | Rolka lewa górna: typ (gładka / zębata) i średnica pod paskiem | sprawdzian rolek | zębata, 12 do 14 | typ, mm |
| **M33b** ● | Rolka lewa dolna: typ i średnica | sprawdzian rolek | gładka, 13 | typ, mm |
| **M33c** ● | Rolka prawa górna: typ i średnica | sprawdzian rolek | gładka, 13 | typ, mm |
| **M33d** ● | Rolka prawa dolna: typ i średnica | sprawdzian rolek | zębata, 12 do 14 | typ, mm |
| **M34a** ● | Rolka zębata: wysokość całkowita | suwmiarka | 12,0 | mm |
| **M34b** ● | Rolka gładka: wysokość całkowita | suwmiarka | 13,5 | mm |
| **M35** ● | Rolki: średnica kołnierza | suwmiarka | 18,0 zębata, 15,0 gładka | mm |
| **M36** ● | Rolki: średnica otworu na śrubę | suwmiarka | 5,0 | mm |

M34 do M36 mierz na rolce zdjętej ze śruby albo suwmiarką od góry. Przy różnych rolkach zapisz każdą osobno w uwagach.

## D. Położenie rolek

Zmierz od przedniej ścianki belki do środka śruby każdej rolki. Prościej: do bliższej krawędzi śruby plus połowa jej średnicy.

![](instrukcja/pom_12_polozenie.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M37a** | Oś bliższej rolki od przedniej ścianki belki | suwmiarka | 15,0 | mm |
| **M37b** | Oś dalszej rolki od przedniej ścianki belki | suwmiarka | 28,5 | mm |

Rysunek pokazuje mocowanie z modelu. Jeżeli u Ciebie rolki stoją jedna nad drugą albo za belką, wpisz to w uwagach i dołącz zdjęcie F5.

## E. Oś X: szyna i wózek

Szerokość szyny mówi, co jest zamontowane. Model ma MGN9H, rysunki w pracy wskazują otwory 20x20 (MGN12H), a tekst pracy mówi o MGN15.

![](instrukcja/pom_13_osX.png)

![](instrukcja/pom_13_bok.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M40a** ● | Szerokość szyny X | suwmiarka | 9 w modelu; możliwe 12 albo 15 | mm |
| **M40b** | Długość szyny X | miara | brak w modelu | mm |
| **M41a** ● | Wózek X: rozstaw śrub wzdłuż szyny | szablon wózka | 16,0 (MGN9H) albo 20,0 (MGN12H) | mm |
| **M41b** ● | Wózek X: rozstaw śrub w poprzek szyny | szablon wózka | 15,0 (MGN9H) albo 20,0 (MGN12H) | mm |
| **M42** ● | Od spodu belki do środka szyny X | suwmiarka | 10,1 | mm |
| **M43** ● | Od przedniej ścianki belki do ścianki wózka X | suwmiarka | 10,0 | mm |

Jeżeli szyna X leży na **górze** belki, a nie z przodu, zmierz M42 od przedniej ścianki belki, a M43 od górnej ścianki belki. Dopisz to w uwagach.

## E. Płyta głowicy i pasek

Płyta głowicy to drukowana część między wózkiem X a głowicą. Do niej przykręcany jest zacisk paska. Rysunek pokazuje płytę z modelu. Jeżeli Twoja wygląda inaczej, zmierz to, co się zgadza, a resztę pokaż na zdjęciu z linijką obok.

![](instrukcja/pom_14_plyta.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M44a** ● | Płyta głowicy: szerokość | suwmiarka | 53,5 | mm |
| **M44b** ● | Płyta głowicy: wysokość | suwmiarka | 55,0 | mm |
| **M44c** | Płyta głowicy: grubość przy pasku | suwmiarka | 10,5 | mm |
| **M45a** ● | Wkładki paska: rozstaw w poziomie, w parze | suwmiarka | 8,5 | mm |
| **M45b** ● | Wkładki paska: rozstaw w pionie | suwmiarka | 16,8 i 16,6 | mm |
| **M45c** ● | Wkładki paska: od lewej pary do prawej | suwmiarka | 38,0 | mm |
| **M45d** ● | Gwint wkładek w płycie głowicy | śruba M3 | M3 | gwint |

M45d: wkręć palcami śrubę M3 w każdą wkładkę. Wchodzi bez oporu na 3 obroty: gwint M3.

## E. Pasek przy głowicy i dysza

**Zmierz to przed wyjęciem pasków i zdjęciem głowicy.** Środek paska to średnia z jego górnej i dolnej krawędzi. Paski mierz tuż przy głowicy, a nie przy rolkach.

![](instrukcja/pom_15_pasek.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M46a** ● | Środek dolnego paska od spodu belki, przy głowicy | suwmiarka | 3,5 | mm |
| **M46b** ● | Środek górnego paska od spodu belki, przy głowicy | suwmiarka | 20,1 | mm |
| **M46c** ● | Od przedniej ścianki belki do grzbietu paska przy głowicy | suwmiarka | 20,4 do 21,8 | mm |
| **M47** | Odległość między lewym i prawym zaciskiem paska | suwmiarka | 24,0 | mm |
| **M48** ● | Od spodu belki w dół do końca dyszy | suwmiarka | 20,8 | mm |



## F. Pasek i silniki


![](instrukcja/pom_16_silnik.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M50a** ● | Szerokość paska | suwmiarka | 9,0 | mm |
| **M50b** ● | Grubość paska z zębem | suwmiarka | 1,38 | mm |
| **M51** ● | Liczba zębów kół na silnikach XY | wzrok | 20 | szt. |
| **M52** | Wał silnika XY: średnica i kształt (okrągły / ścięcie D) | suwmiarka | 5,0 | mm |
| **M53** ● | Długość korpusu silnika XY | suwmiarka | 48 w projekcie | mm |
| **M54a** | Długość paska dolnego, jeżeli jest zdjęty | miara | nieznane | mm |
| **M54b** | Długość paska górnego, jeżeli jest zdjęty | miara | nieznane | mm |
| **M55** | Masa kawałka paska i jego długość | waga | 10 do 15 g na 1 m | g, mm |

M55: odetnij albo znajdź ścinek paska, najlepiej ponad 300 mm. Zważ go i podaj masę oraz długość.

## G. Oś Z, krańcówki, stół


![](instrukcja/pom_17_drobne.png)

| Nr | Co zmierzyć | Czym | Oczekiwane | Zmierzone |
|---|---|---|---|---|
| **M60a** ● | Wózek Z: rozstaw śrub wzdłuż szyny | szablon wózka | 25,0 (MGN15H) albo 20,0 (MGN15C) | mm |
| **M60b** ● | Wózek Z: długość całkowita | suwmiarka | 58,8 (MGN15H) albo 42,1 (MGN15C) | mm |
| **M61** | Długość szyny Z | miara | 400 | mm |
| **M62** ● | Długość korpusu silnika Z | suwmiarka | 40 | mm |
| **M63a** ● | Klocek nakrętki Tr8: szerokość | suwmiarka | 34,0 | mm |
| **M63b** ● | Klocek nakrętki Tr8: wysokość | suwmiarka | 33,0 | mm |
| **M63c** ● | Klocek nakrętki Tr8: grubość | suwmiarka | 12,0 | mm |
| **M63d** ● | Klocek nakrętki Tr8: rozstaw otworów mocujących | suwmiarka | 20,0 | mm |
| **M64a** ● | Krańcówka: rozstaw otworów | suwmiarka | 9,5 | mm |
| **M64b** ● | Krańcówka: długość korpusu | suwmiarka | 20,0 | mm |
| **M65** | Rezystancja grzałki stołu na zimno | miernik | powyżej 2,4 | Ω |
| **M66a** | Płyta grzewcza: szerokość | miara | 310 | mm |
| **M66b** | Płyta grzewcza: głębokość | miara | 310 | mm |

M60 mierz jak wózek Y: szablonami albo suwmiarką. M65: wtyczka wyjęta, przewody grzałki odłączone od płyty głównej, miernik na najmniejszym zakresie Ω.

## Zdjęcia do zrobienia

Zrób je **przed** odkręcaniem, przy dobrym świetle. Na zbliżeniach połóż obok linijkę albo miarę.

![](instrukcja/pom_18_zdjecia.png)

- **F1** cała góra drukarki
- **F2** gantry prosto z góry
- **F3** lewe mocowanie, z zewnątrz
- **F4** prawe mocowanie, z zewnątrz
- **F5** lewe mocowanie od wewnątrz, z wózkiem i rolkami
- **F6** głowica z przodu
- **F7** głowica z tyłu: płyta, wózek X, zacisk paska
- **F8** jeden silnik XY z kołem i paskiem
- **F9** belka po wyjęciu: oba końce z otworami, obok miara
- **F10** tabliczka silnika XY i silnika Z



## Co zrobię z wynikami

1. Wpiszę wartości do jednego pliku `pomiary.json`. Numery M1, M2… są takie same jak w formularzu.
2. Skrypt `przebuduj.py` sprawdzi je i pokaże, co mieści się w regulacji nowych części, co przeliczy się samo, a co wymaga zmiany konstrukcji.
3. Przebuduję części, złożenie, kontrole kolizji, płyty do druku i instrukcję.
4. Dostaniesz nowe pliki i listę zmian. Wtedy zaczniesz druk.

| Część | Zależy od | Co się zmieni |
|---|---|---|
| Uchwyty gantry, lewy i prawy | M15, M16, M21 do M27, M33 do M36 | miejsce na belkę, otwory, położenie i wysokość rolek |
| Mocowanie uchwytów do wózków Y | M15, M16, M11 | rozstaw i długość śrub M3 |
| Zacisk paska przy głowicy | M44, M45, M46, M50 | otwory, wysokość obu pasków, rowek na pasek |
| Połączenie głowicy z wózkiem X | M40 do M45, M48 | płyta pośrednia, tylko jeżeli obecna nie pasuje |
| Mocowania silników XY | M2, M3, M53 | luz nad silnikiem, regulacja |
| Oś Z | M60, M62, M63 | otwory pod wózek, klocek nakrętki, wysokość |
| Uchwyt krańcówek | M64 | otwory |
| Śruby M5 i nakrętki T | M8 | długości na liście zakupów |

**Belka 400 mm zmieni najwięcej.** Nowe szyny Y leżą na górze profili, 510 mm od siebie. Uchwyty musiałyby wtedy sięgnąć po ok. 50 mm dalej z każdej strony. To nowa konstrukcja i nowe obliczenie sztywności.

**Do poprawienia mam już teraz:** zacisk paska trzyma pasek ok. 2 mm niżej, niż prowadzą go rolki. Wyrównam to razem z nowym zaciskiem.

**Założenie do potwierdzenia.** „Mocowanie głowicy” rozumiem jako połączenie głowicy z wózkiem osi X i zacisk paska. Samej głowicy i mocowania BLTouch nie zmieniam.

**Wstrzymaj druk do czasu dopasowania**

| Płyty | Dlaczego |
|---|---|
| PLA 2 zacisk paska | zależy od M44 do M46 i M50 |
| PLA 4 krańcówki | zależy od M64 |
| PLA 5 i 6 mocowania FL i RL | zależą od ramy i silników |
| PLA 7 uchwyty gantry | zależą od belki, wózków i rolek |
| PLA 3 i 8 do 12 przyrządy i tuleje | wymiary mogą się zmienić z ramą i rolkami |
| ASA 1 do 14, TPU | części końcowe |
