# Drukarka AWD CoreXY: montaż, druk części i serwis

Wersja obrazkowa: `INSTRUKCJA_MONTAZU.pdf`. Ten plik ma tę samą treść.

![](instrukcja/00_calosc.png)

Całość sprawdzona w modelu CAD, **jeszcze nie na maszynie**. **Najpierw zmierz obecną drukarkę (część M) i drukuj tylko płyty z `druk/POMIARY`.** Części zmienią się po pomiarach. Kroki montażu idą po kolei od 1 do 25. Litery na rysunku to zespoły drukarki.

# 0. Zanim zaczniesz




## Jak czytać rysunki


| Na rysunku | Znaczenie |
|---|---|
| Pomarańczowe | część, którą zakładasz w tym kroku |
| Niebieskie | przyrząd, podpora albo kabel |
| Szare | już stoi |
| Czarna strzałka | kierunek ruchu części |
| Koło z powiększeniem | ten sam fragment z bliska |
| Kreskowany przekrój | część przecięta, żeby było widać środek |
| Kółko z napisem PRZÓD | strzałka pokazuje przód drukarki |

**Strony** patrząc od przodu: L = lewa, R na końcu kodu = prawa. Pierwsza litera F = przód, R = tył. Czyli RL to tył z lewej, FR to przód z prawej. Z1 = lewa, Z2 = tył, Z3 = prawa. Te same kody są wytłoczone na wydrukach.

**Ramka „Potrzebne w tym kroku”** pokazuje części, śruby w skali 1:1, liczbę podkładek pod łbem i klucz.

### Narzędzia
Imbus 4 mm krótki i długi (M5), 3 mm (M5 z łbem kulistym), 2,5 i 2 mm (M3, M2,5), klucz płaski 8 mm, suwmiarka, miara 1 m, kątownik stalowy, poziomica, telefon z aplikacją do pomiaru częstotliwości, opaski, klej epoksydowy, piłka do metalu i pilnik do tulei.

### Zmierz przed drukiem
| Co | Założyłem | Wstrzymuje |
|---|---|---|
| Belka karbonowa i otwory | 500 mm; 7,05 i 20,05 z lewej, 7,35 i 20,35 z prawej | **oba uchwyty gantry, krok 6** |
| Gwint tulejek w płycie głowicy | M3 | dociski paska |
| Rozstaw otworów krańcówek | 9,5 mm, M2,5 | uchwyt XY |
| Wózki osi Z | MGN15H, otwory 25×25 | ramiona Z |
| Długość silników Z | 40 mm | mocowania Z1–Z3 |
| Wysokość rolek i ich łożyska | 12 i 13,5 mm; styk tylko z wewnętrznym pierścieniem | długość tulei |

### Kątowniki ramy, które nie wracają na miejsce
- 4 dolne z przodu, na górze dolnego pierścienia: stoją tam silniki Z1 i Z3.
- 1 dolny przy środkowym tylnym słupku, z prawej: stoi tam Z2.
- 4 poziome w narożach profili środkowych: zastępują je mocowania XY.



## 0a. Nakrętka T w rowku

Potrzebne: tylko nakrętki T obrotowe albo wkładane z góry.

![](instrukcja/00t_ok.png)
![](instrukcja/00t_zle.png)

Włóż nakrętkę wzdłuż rowka i dokręcaj. Ma obrócić się w poprzek. **Poruszaj częścią: jeśli drgnie, nakrętka stoi źle.**

> **Uwaga:** Nakrętek wsuwanych od końca profilu po skręceniu ramy już nie założysz.


## 0b. Długość śruby w rowku

![](instrukcja/00t_przekroj.png)

Śruba ma wystawać z części **4,5–5,2 mm**. Dlatego przy każdej śrubie podaję liczbę podkładek 1 mm.

> **Uwaga:** Za długa śruba oprze się o dno rowka i nic nie dociśnie, choć klucz pokaże opór.


## Jak mocno dokręcać


To szacunek, nie pomiar.

| Połączenie | Moment |
|---|---|
| M5, kątownik metalowy | 4–5 Nm |
| M5 przez wydruk z ASA, z podkładką | 2–2,5 Nm, czyli krótkim ramieniem klucza do wyraźnego oporu |
| M5 blokady sań | 2 Nm |
| **M5 osi rolek** | **0,5 Nm, czyli dwoma palcami.** Rolka ma się kręcić, a widełki nie mogą się zginać |
| M3 w silnik, wózek i szynę | 0,6–1 Nm |
| M3 docisku paska | 0,4–0,5 Nm |

ASA siada pod śrubą. **Dociągnij wszystko po dobie i po pierwszych 5 godzinach druku.** Osi rolek nie dociągaj mocniej niż 0,5 Nm.

### Zakupy poza śrubami
3 × śruba Tr8x8 400 mm, 3 × łożysko 608, 3 × kula Ø10, 6 × kołek Ø5×20, 3 × sprężyna Ø10×25, pręt gwintowany, 5 × płaskownik 20×3 po 1 m, guma 3 mm albo TPU, **rurka Ø5×7 z aluminium albo mosiądzu, 10 cm**, filament. Magnesów nie kupuj. Pełna lista: `LISTA_CZESCI.md`.



## Śruby w skali 1:1


Drukuj tę stronę w skali **100%**, bez „dopasuj do strony”. Linijka ma mieć 170 mm. Przyłóż śrubę do rysunku.



Rysunki śrub w skali 1:1 są w PDF.

Liczby to potrzeba bez zapasu i bez śrub kątowników ramy. Podkładek M5 1 mm potrzeba ok. 280, nakrętek T M5 119, nakrętek M5 39.



## Wszystkie wydruki

Miniatury wszystkich części są w PDF.


## Wszystkie wydruki, ciąg dalszy

Miniatury wszystkich części są w PDF.


## Przyrządy i wymiary, które ustawiają


| Wymiar ramy | Wartość | Przyrząd | Krok |
|---|---|---|---|
| Kąty naroży | 90° w trzech płaszczyznach | `narozny_3x90` ×4 | 1 |
| Przekątna pierścienia | 749,5 mm, różnica do 0,5 | miara | 1 |
| Przekątna boku | 815,7 mm, różnica do 0,5 | miara | 1 |
| Górny do środkowego profilu, przód i tył | 100,00 mm | `wysokosc_X_100.00` ×2 | 2 |
| Górny do środkowego profilu, boki | 118,50 mm | `wysokosc_Y_118.50` ×2 | 2 |
| Lewy tylny słupek do środkowego | 205,2 mm | `wzorzec_slupka_205.2` **nowy** | 2 |
| Koniec szyny Y do tylnego słupka | 31,5 mm | `wzorzec_konca_szyny_Y_31.5` **nowy** | 3 |
| Szyna na środku profilu, też szyny Z | ±0,1 mm | `siodlo_szyny` ×2 | 3, 4 |
| Rozstaw szyn Y | 510,1 mm | `rozstaw_szyn_A` i `_B` | 3 |
| Dół szyn Z1 i Z3 / Z2 | 39,5 / 63 mm | `wzorzec_szyn_Z_400` | 4 |
| Dalsza krawędź koła od silnika | 22,5 mm | `przymiar_kola_22.5` **nowy** | 7 |
| Długość tulei rolek | 1,6 / 3,6 / 17,3 / 19,4 mm | `szablon_tulei` **nowy** | 6, 8, 9 |
| Kula tylna od boku ramy stołu | 123,0 mm | `wzorzec_kuli_123.0` **nowy** | 17 |

**Bez przyrządu:** odległość słupków ustala długość profili 490 mm. Uchwyty elektroniki ustaw miarą, wystarczy ±1 mm. Otwory płaskowników wiercisz według gotowej ramy.

**Najpierw sprawdź same przyrządy** suwmiarką i kątownikiem. Przenoszą błąd drukarki, na której powstały. Brak uzupełnij folią, nadmiar spiłuj.

`wzorzec_slupka_205.2` ma regulowany koniec: łeb śruby M5x16 z nakrętką w kieszeni i kontrą. Ustaw suwmiarką 205,2 mm i zablokuj kontrę. Śrubę i 2 nakrętki potem odzyskasz.



# M. Pomiar obecnej drukarki




## Zanim zaczniesz

Zmierz drukarkę taką, jaka stoi teraz, ze starymi mocowaniami. Wartości wpisz do formularza i odeślij. Dopiero potem dopasuję cały projekt.

**Teraz drukuj tylko płyty z folderu `druk/POMIARY`.** Wszystkie mocowania (PLA 2 do 12 i ASA) poczekają na projekt dopasowany do pomiarów.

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

**Nie zsuwaj wózków z szyn.** Mogą z nich wypaść kulki. Końce szyn zabezpiecz opaską zaciskową albo taśmą. **Nie wierć i nie przycinaj belki.**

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


# P. Druk krok po kroku




## Druk na P2S: ustawienia

> **Druk mocowań jest wstrzymany.** Teraz drukuj tylko dwie płyty z `druk/POMIARY`. Płyty PLA 2–12, ASA i TPU zmienią się po Twoich pomiarach.

Wszystkie części drukujesz na **Bambu Lab P2S** z dyszą 0,4 mm. Pole ma 256 × 256 × 256 mm i **mieszczą się w nim wszystkie części**. Długie listwy rozstawu szyn (292 mm) leżą po przekątnej.

### Jak wydrukować płytę
1. Otwórz w Bambu Studio plik `.3mf` bez „gcode” w nazwie. Części są ułożone, a ustawienia wpisane.
2. Sprawdź dyszę 0,4 mm i płytę **Textured PEI**.
3. Przypisz filament z projektu do swojej szpuli w AMS.
4. Kliknij „Potnij płytę”, obejrzyj pierwszą warstwę i podpory, drukuj.

### Ustawienia materiałów
Temperatury są z profilu producenta dla P2S. Nie zmieniałem ich.

| | PLA | ASA | TPU 95A |
|---|---|---|---|
| Profil filamentu | Generic PLA | Generic ASA | Generic TPU |
| Dysza / stół | 220 / 55 °C | 260 / 90 °C | 240 / 35 °C |
| Chłodzenie części | 100% | 10–80%, profil dobiera sam | 100% |
| Drzwi i pokrywa | mogą być zamknięte; przy zatorach w dyszy uchyl drzwi | **zamknięte** | dowolnie |
| Suszenie | zwykle niepotrzebne | 80 °C, 8 h | 65–75 °C, 12–18 h |
| Brim | automatyczny | 5 mm | automatyczny |
| Podawanie | AMS | AMS | **szpula zewnętrzna** |

- **ASA od Bambu:** wybierz `Bambu ASA`. Ma wtedy dyszę 270 °C i stół 100 °C.
- **ASA, przed startem:** nagrzewaj stół 15–20 minut z zamkniętymi drzwiami. P2S nie ma grzałki komory. Po druku poczekaj, aż stół ostygnie, zanim otworzysz drzwi. Zadbaj o wentylację.
- **Klej:** na Textured PEI zwykle zbędny. Gdy róg się podnosi, daj cienką warstwę kleju w sztyfcie.
- **TPU 95A nie wkładaj do AMS:** jest za miękkie. Wyjątkiem jest filament opisany „TPU for AMS”.
- **AMS:** nie wiem, który masz wariant. Sprawdź nazwę na obudowie albo w Studio, bo od niej zależy suszenie w AMS. Jedna płyta to jeden materiał i kolor, więc nic nie idzie na przeładowanie.

### Profile w `druk/profile`
| Profil | Obrysy, wypełnienie | Do czego |
|---|---|---|
| AWD PLA prototyp | 3, 15% | przymiarka |
| AWD PLA przyrzady | 4, 40% | przyrządy do ramy |
| AWD ASA konstrukcja | 6, 60% | mocowania |
| AWD ASA gantry 70 | 6, 70% | uchwyty gantry |
| AWD ASA lite 100 | 6, 100% | FR, T22, T23, ramiona Z |
| AWD ASA lekkie 40 | 4, 40% | elektronika |
| AWD PLA / ASA zacisk paska | 3 / 4, 100%, warstwa 0,12 | dociski, kliny, tuleje do próby |

6 obrysów i min. 60% wypełnienia są z Twojej pracy, a obliczenia sztywności zakładają prawie pełny materiał. Dlatego nie zszedłem niżej w częściach nośnych.

### Skąd te dane
Pole, temperatury i suszenie: profile w zainstalowanym Bambu Studio 2.9 (wersja 02.09.00.74). Dysza do 300 °C, stół do 110 °C, obsługa ASA i zakaz TPU 95A w AMS: strony producenta, czytane z wyników wyszukiwarki 27.12.2026, bo same strony odrzuciły pobranie: bambulab.com/en/p2s/specs, wiki.bambulab.com/en/knowledge-sharing/tpu-printing-guide, bambulab.com/en-us/filament/asa.



## Druk: kolejność płyt


> **Druk mocowań jest wstrzymany.** Teraz drukuj tylko dwie płyty z `druk/POMIARY`. Płyty PLA 2–12, ASA i TPU zmienią się po Twoich pomiarach.

**Kolejność**

1. `druk/POMIARY`: płyta 1, ok. 1 h 32 min, 43 g PLA. Płyta 2 to te same szablony co PLA 1.
2. Pomiar według części M albo `POMIARY_STANU_OBECNEGO.pdf`. Odsyłasz arkusz.
3. Dopasowuję cały projekt i wymieniam pliki poniżej.
4. PLA 1–7: przymiarka mocowań, potem PLA 8–12, ASA i TPU.

Poniższa lista pokazuje obecną wersję. Czasy i masy będą się nieco różnić.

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


Czas i masa pochodzą z cięcia w Bambu Studio.

| Materiał | Sztuk | Czas | Zużycie | Kup |
|---|---|---|---|---|
| PLA | 59 | 53 h | 1,4 kg | 2 kg |
| ASA | 120 | 113 h | 2,6 kg | 3,1 kg |
| TPU | 8 | 2 h | 32 g | najmniejsza szpula |




## PLA 1 i PLA 2

### PLA 1. Szablony belki

![](instrukcja/druk/A1_1.png)



**Plik:** `PLA_1_Szablony_belki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 0:11. **Filament:** 4 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** brak.



**Części:** `szablon_belki_lewy`, `szablon_belki_prawy`

**Sprawdź:** Przyłóż rantami do końca i boku belki, z obu stron. Zapisz odczyt środka każdego otworu. Długość belki: zaznacz z obu stron kreskę 50 mm, zmierz odległość kresek i dodaj 100 mm.

**Dalej:** Masz 4 odczyty i długość.


### PLA 2. Zacisk paska

![](instrukcja/druk/A2_1.png)



**Plik:** `PLA_2_Zacisk_paska.3mf`

**Płyt w pliku:** 1. **Sztuk:** 6. **Czas:** 0:45. **Filament:** 8 g.

**Ustawienia:** warstwa 0,12 mm, 3 obrysy, wypełnienie 100%.

**Podpory:** brak.



**Części:** `docisk_lewy`, `docisk_prawy`, `klin_paska` ×4

**Sprawdź:** Przykręć docisk do płyty głowicy, włóż pasek zębami w rowki i wsuń klin. Zapisz, czy zęby pasują i czy M3 trafia w tulejki.

**Dalej:** Pasek nie wysuwa się przy mocnym pociągnięciu ręką.



## PLA 3 i PLA 4

### PLA 3. Narożnik ramy, pierwszy z czterech

![](instrukcja/druk/A3_1.png)



**Plik:** `PLA_3_Naroznik_ramy.3mf`

**Płyt w pliku:** 1. **Sztuk:** 1. **Czas:** 4:50. **Filament:** 138 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** niebieskie na rysunku.



**Części:** `narozny_3x90`

**Sprawdź:** Zmierz kątownikiem stalowym szczelinę na 100 mm w każdej z 3 płaszczyzn.

**Dalej:** Szczelina najwyżej 0,1 mm. Ten narożnik zostaje jako przyrząd.


### PLA 4. Uchwyt krańcówek

![](instrukcja/druk/A4_1.png)



**Plik:** `PLA_4_Uchwyt_krancowek.3mf`

**Płyt w pliku:** 1. **Sztuk:** 1. **Czas:** 1:09. **Filament:** 28 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** niebieskie na rysunku.



**Części:** `uchwyt_krancowek_XY`

**Sprawdź:** Załóż na lewy profil Y z krańcówkami. Zapisz rozstaw ich otworów (założyłem 9,5 mm).

**Dalej:** Obie krańcówki klikają.



## PLA 5 i PLA 6

### PLA 5. Mocowanie FL

![](instrukcja/druk/A5_1.png)



**Plik:** `PLA_5_FL_mocowanie.3mf`

**Płyt w pliku:** 1. **Sztuk:** 1. **Czas:** 2:02. **Filament:** 49 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** niebieskie na rysunku.



**Części:** `FL_mocowanie`

**Sprawdź:** Załóż na lewy przedni róg ramy z silnikiem. Zapisz luz na profilu, przejście M5 i dojście klucza.

**Dalej:** Część leży płasko, silnik wchodzi.


### PLA 6. Komplet RL

![](instrukcja/druk/A6_1.png)



**Plik:** `PLA_6_Komplet_RL.3mf`

**Płyt w pliku:** 1. **Sztuk:** 3. **Czas:** 3:29. **Filament:** 97 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** niebieskie na rysunku.



**Części:** `RL_sanie`, `RL_wspornik_zewn`, `RL_wspornik_wewn`

**Sprawdź:** Załóż na lewy tylny róg i przesuń sanie. Sprawdź gniazda nakrętek M5 i wysokość koła względem paska.

**Dalej:** Sanie chodzą równo na całej podziałce.



## PLA 7 i PLA 8

### PLA 7. Uchwyty gantry

![](instrukcja/druk/A7_1.png)



**Plik:** `PLA_7_Uchwyty_gantry_po_szablonie_belki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 3:29. **Filament:** 100 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** niebieskie na rysunku.



**Części:** `uchwyt_gantry_lewy_v2`, `uchwyt_gantry_prawy_v2`

**Sprawdź:** **Dopiero po pomiarze belki.** Załóż na wózki z belką i rolkami. Zapisz luz belki, trafienie M5 i wysokość rolek.

**Dalej:** Nic nie trzeba dociskać siłą.


### PLA 8. Tuleje do próby

![](instrukcja/druk/A8_1.png)



**Plik:** `PLA_8_Tuleje_do_proby.3mf`

**Płyt w pliku:** 1. **Sztuk:** 26. **Czas:** 0:48. **Filament:** 5 g.

**Ustawienia:** warstwa 0,12 mm, 3 obrysy, wypełnienie 100%.

**Podpory:** brak.



**Części:** `tuleja_1_6` ×4, `tuleja_3_6` ×2, `tuleja_17_3` ×2, `tuleja_19_4` ×2, `tuleja_1_6_plus` ×2, `tuleja_1_6_minus` ×2, `tuleja_3_6_plus` ×2, `tuleja_3_6_minus` ×2, `tuleja_17_3_plus` ×2, `tuleja_17_3_minus` ×2, `tuleja_19_4_plus` ×2, `tuleja_19_4_minus` ×2

**Sprawdź:** Złóż stosy z rozdziału „Tuleje rolek” w uchwytach z płyty 7.

**Dalej:** Rolki kręcą się bez luzu góra–dół. Wtedy tnij rurkę.



## PLA 9 i PLA 10

### PLA 9. Małe przymiary i szablon tulei

![](instrukcja/druk/A9_1.png)



**Plik:** `PLA_9_Male_przymiary_i_szablon_tulei.3mf`

**Płyt w pliku:** 1. **Sztuk:** 6. **Czas:** 5:31. **Filament:** 142 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** brak.



**Części:** `wzorzec_szyn_Z_400`, `przymiar_kola_22.5`, `wzorzec_konca_szyny_Y_31.5`, `szablon_tulei`, `wzorzec_kuli_123.0`, `wzorzec_slupka_205.2`

**Sprawdź:** Suwmiarką: 39,5 i 63,0; 22,5; 31,5; 123,0 mm. Otwory szablonu tulei: 1,6 / 3,6 / 17,3 / 19,4 głębokości.

**Dalej:** Odchyłka najwyżej 0,1 mm. Kroki 2, 3, 4, 7, 17.


### PLA 10. Narożniki ramy, pozostałe 3

![](instrukcja/druk/A10_1.png)



**Plik:** `PLA_10_Narozniki_ramy_pozostale_3.3mf`

**Płyt w pliku:** 1. **Sztuk:** 3. **Czas:** 14:30. **Filament:** 412 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** niebieskie na rysunku.



**Części:** `narozny_3x90` ×3

**Sprawdź:** Kątownik, jak przy pierwszym narożniku.

**Dalej:** Komplet 4 szt. do kroku 1.



## PLA 11 i PLA 12

### PLA 11. Wzorce wysokości i siodła

![](instrukcja/druk/A11_1.png)



**Plik:** `PLA_11_Wzorce_wysokosci_i_siodla.3mf`

**Płyt w pliku:** 1. **Sztuk:** 6. **Czas:** 10:05. **Filament:** 279 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** brak.



**Części:** `wysokosc_X_100.00` ×2, `wysokosc_Y_118.50` ×2, `siodlo_szyny` ×2

**Sprawdź:** Suwmiarką: 100,00 i 118,50 mm. Obie sztuki każdej pary muszą być równe.

**Dalej:** Różnica w parze najwyżej 0,05 mm. Kroki 2, 3 i 4.


### PLA 12. Listwy rozstawu szyn, po przekątnej

![](instrukcja/druk/A12_1.png)



**Plik:** `PLA_12_Listwy_rozstawu_szyn_po_przekatnej.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 5:44. **Filament:** 152 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** brak.



**Części:** `rozstaw_szyn_A`, `rozstaw_szyn_B`

**Sprawdź:** Skręć obie listwy i zmierz rozstaw: 510,1 mm.

**Dalej:** Odchyłka najwyżej 0,1 mm. Krok 3.



## ASA 1 i ASA 2

### ASA 1. Sanie, sprawdzenie skurczu

![](instrukcja/druk/B1_1.png)



**Plik:** `ASA_1_Sanie_sprawdzenie_skurczu.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 3:52. **Filament:** 77 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `RL_sanie`, `RR_sanie`

**Sprawdź:** **Kalibracja skurczu.** Po ostygnięciu zmierz długość sań: model ma 92,8 mm. Skurcz w % = zmierzone / 92,8 × 100. Wpisz go w ustawieniach filamentu jako „Skurcz” i potnij resztę płyt od nowa.

**Dalej:** Sanie wchodzą we wspornik i nakrętka M5 w gniazdo. Krok 15.


### ASA 2. Silniki Z1 i Z3

![](instrukcja/druk/B2_1.png)



**Plik:** `ASA_2_Silniki_Z1_i_Z3.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 17:15. **Filament:** 391 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `Z_silnik_lewy`, `Z_silnik_prawy`

**Sprawdź:** Silnik ma wejść w gniazdo, M5 przechodzi bez wiercenia.

**Dalej:** Krok 5.



## ASA 3 i ASA 4

### ASA 3. Silnik Z2, łożyska Z

![](instrukcja/druk/B3_1.png)



**Plik:** `ASA_3_Silnik_Z2_lozyska_Z.3mf`

**Płyt w pliku:** 1. **Sztuk:** 4. **Czas:** 12:13. **Filament:** 272 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `Z_silnik_tyl`, `Z_lozysko_lewe`, `Z_lozysko_prawe`, `Z_lozysko_tyl`

**Sprawdź:** Łożysko 608 wciska się mocnym naciskiem dłoni.

**Dalej:** Kroki 5 i 10.


### ASA 4. Uchwyty gantry, po pomiarze belki

![](instrukcja/druk/B4_1.png)



**Plik:** `ASA_4_Uchwyty_gantry_po_pomiarze_belki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 6:10. **Filament:** 128 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 70%.

**Podpory:** niebieskie na rysunku.



**Części:** `uchwyt_gantry_lewy_v2`, `uchwyt_gantry_prawy_v2`

**Sprawdź:** **Tylko po pomiarze belki i próbie płyty PLA 7.** Zmierz widełki: 34,95 z lewej, 34,90 z prawej.

**Dalej:** Belka wchodzi z równym luzem. Krok 6.



## ASA 5 i ASA 6

### ASA 5. Przód XY lity: FR, T22, T23

![](instrukcja/druk/B5_1.png)



**Plik:** `ASA_5_Przod_XY_lity_FR_T22_T23.3mf`

**Płyt w pliku:** 1. **Sztuk:** 3. **Czas:** 5:38. **Filament:** 144 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 100%.

**Podpory:** niebieskie na rysunku.



**Części:** `FR_mocowanie`, `t022_blok`, `t023_blok`

**Sprawdź:** Zmierz widełki T22 i T23: 17,3 mm.

**Dalej:** Stos z tulejami wchodzi bez rozpychania. Kroki 8 i 9.


### ASA 6. FL, krańcówki, narożniki stołu

![](instrukcja/druk/B6_1.png)



**Plik:** `ASA_6_FL_krancowki_narozniki_stolu.3mf`

**Płyt w pliku:** 1. **Sztuk:** 6. **Czas:** 7:01. **Filament:** 150 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `FL_mocowanie`, `uchwyt_krancowek_XY`, `Z_naroznik_stolu` ×4

**Sprawdź:** Przymiarka jak płyty PLA 4 i 5.

**Dalej:** Kroki 7, 16 i 17.



## ASA 7 i ASA 8

### ASA 7. Ramiona Z i gniazda kul, lite

![](instrukcja/druk/B7_1.png)



**Plik:** `ASA_7_Ramiona_Z_i_gniazda_kul_lite.3mf`

**Płyt w pliku:** 2. **Sztuk:** 6. **Czas:** 11:50. **Filament:** 354 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 100%.

**Podpory:** niebieskie na rysunku.



**Części:** `Z_ramie_lewe_400`, `Z_ramie_prawe_400`, `Z_ramie_tyl_400`, `Z_kula_lewa`, `Z_kula_prawa`, `Z_kula_tyl`

**Sprawdź:** Kołek Ø5 i kula Ø10 wchodzą w gniazda na lekki wcisk.

**Dalej:** Kroki 11 i 17.


### ASA 8. Nóżki

![](instrukcja/druk/B8_1.png)



**Plik:** `ASA_8_Nozki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 8. **Czas:** 6:54. **Filament:** 141 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** brak.



**Części:** `nozka_gorna` ×4, `nozka_dolna` ×4

**Sprawdź:** Nakrętka M5 wchodzi w gniazdo.

**Dalej:** Krok 13.



## ASA 9 i ASA 10

### ASA 9. Tylne wsporniki RL i RR

![](instrukcja/druk/B9_1.png)



**Plik:** `ASA_9_Tylne_wsporniki_RL_i_RR.3mf`

**Płyt w pliku:** 1. **Sztuk:** 4. **Czas:** 10:13. **Filament:** 212 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `RL_wspornik_zewn`, `RL_wspornik_wewn`, `RR_wspornik_zewn`, `RR_wspornik_wewn`

**Sprawdź:** Przesuń sanie z płyty ASA 1 po wsporniku.

**Dalej:** Krok 14.


### ASA 10. Zacisk paska i podkładki

![](instrukcja/druk/B10_1.png)



**Plik:** `ASA_10_Zacisk_paska_i_podkladki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 40. **Czas:** 1:26. **Filament:** 14 g.

**Ustawienia:** warstwa 0,12 mm, 4 obrysy, wypełnienie 100%.

**Podpory:** brak.



**Części:** `docisk_lewy`, `docisk_prawy`, `klin_paska` ×4, `zderzak_przod` ×2, `tulejka_stolu`, `plytka_ADXL`, `podkladka_M5_0_4` ×10, `podkladka_M5_0_6` ×10, `podkladka_M5_1_0` ×10

**Sprawdź:** Pasek w rowkach docisku. Podkładki zmierz i posortuj.

**Dalej:** Kroki 3, 18, 19 i 24.



## ASA 11 i ASA 12

### ASA 11. Kable

![](instrukcja/druk/B11_1.png)



**Plik:** `ASA_11_Kable.3mf`

**Płyt w pliku:** 1. **Sztuk:** 33. **Czas:** 3:41. **Filament:** 87 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 100%.

**Podpory:** niebieskie na rysunku.



**Części:** `prowadnica_wiazki_PTFE`, `stol_petla_staly`, `stol_petla_ruchomy`, `wiazka_glowica`, `kotwa_opaski` ×25, `oslona_rowka_200` ×4

**Sprawdź:** Prowadnica wchodzi na profil, a kotwica w rowek.

**Dalej:** Kroki 16, 21 i 23.


### ASA 12. Uchwyty zasilaczy

![](instrukcja/druk/B12_1.png)



**Plik:** `ASA_12_Uchwyty_zasilaczy.3mf`

**Płyt w pliku:** 2. **Sztuk:** 6. **Czas:** 15:17. **Filament:** 341 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** niebieskie na rysunku.



**Części:** `zasilacz_wspornik_L` ×2, `zasilacz_wspornik_P` ×2, `zasilacz_dystans_20` ×2

**Sprawdź:** Przymierz do swoich zasilaczy. Ich wymiary to mój szacunek.

**Dalej:** Krok 22.



## ASA 13 i ASA 14

### ASA 13. Płyta wentylatorów, Pi, półka 5 V

![](instrukcja/druk/B13_1.png)



**Plik:** `ASA_13_Plyta_wentylatorow_Pi_polka_5_V.3mf`

**Płyt w pliku:** 2. **Sztuk:** 3. **Czas:** 4:40. **Filament:** 114 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** brak.



**Części:** `wentylatory_4x4010`, `plytka_Raspberry_Pi4`, `zasilacz_5V_polka`

**Sprawdź:** Przymierz Raspberry Pi i wentylatory 4010.

**Dalej:** Kroki 22 i 23.


### ASA 14. Taca Octopus

![](instrukcja/druk/B14_1.png)



**Plik:** `ASA_14_Taca_Octopus.3mf`

**Płyt w pliku:** 1. **Sztuk:** 1. **Czas:** 6:57. **Filament:** 169 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** niebieskie na rysunku.



**Części:** `taca_Octopus_Max_EZ`

**Sprawdź:** Przymierz płytę Octopus.

**Dalej:** Krok 22.



## TPU 1

### TPU 1. Wkładki nóżek i zderzaki

![](instrukcja/druk/C1_1.png)



**Plik:** `TPU_1_Wkladki_nozek_i_zderzaki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 8. **Czas:** 2:18. **Filament:** 32 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 100%.

**Podpory:** brak.



**Części:** `nozka_wkladka_TPU` ×4, `zderzak_tyl_TPU` ×4

**Sprawdź:** Wkładka ma się uginać pod palcem.

**Dalej:** Kroki 13 i 16.



# A. Rama i szyny




## 1a. Dolny pierścień i słupki

Potrzebne: 4 profile 490 mm, 4 profile 620 mm, kątowniki z obecnej ramy, klucz 4 mm.

![](instrukcja/01a.png)

Połącz profile ze słupkami na płaskim blacie. Kątowniki dokręć **lekko**.


## 1b. Narożniki ustawiają kąty

Potrzebne: 4 × `narozny_3x90`, M5 i nakrętki T z zapasu, wrócą do pudełka, klucz 4 mm.

![](instrukcja/01b.png)

Załóż cztery narożniki od zewnątrz i przykręć je do profili.


## 1c. Przekątne pierścienia

Potrzebne: miara 1 m.

![](instrukcja/01c.png)

Obie przekątne mają mieć **749,5 mm**. Liczy się różnica: najwyżej 0,5 mm. Popraw ściskiem po dłuższej.


## 1d. Górny pierścień i boki

Potrzebne: 4 × `narozny_3x90` (te same), 4 profile 490 mm, kątowniki, klucz 4 mm.

![](instrukcja/01d.png)

Przełóż narożniki na górę i powtórz pomiar. Potem zmierz przekątne czterech boków: **815,7 mm**, różnica do 0,5 mm.

> **Uwaga:** Kątowniki dokręć na krzyż dopiero teraz.


## 2a. Profile środkowe, przód i tył

Potrzebne: 2 × `wysokosc_X_100.00`, 2 profile 490 mm, kątowniki, klucz 4 mm.

![](instrukcja/02a.png)

Wstaw wzorzec między górny a środkowy profil przy obu słupkach. Dociśnij i dokręć.


## 2b. Profile środkowe, boki

Potrzebne: 2 × `wysokosc_Y_118.50`, 2 profile 490 mm, kątowniki, klucz 4 mm.

![](instrukcja/02b.png)

Tak samo po bokach, ale wzorcem **118,50**. Te profile wypadają niżej niż w starej ramie.


## 2c. Słupek środkowy z tyłu

Potrzebne: 1 × `wzorzec_slupka_205.2`, profil 500 mm, kątowniki, klucz 4 mm.

![](instrukcja/02c.png)

Słupek stoi **przed** tylnym profilem. Wzorzec włóż na dole, potem na górze.


## 3a. Lewa szyna Y: baza

Potrzebne: 1 × `wzorzec_konca_szyny_Y_31.5` (wzorzec 31,5), 2 × `siodlo_szyny`, szyna MGN15 400 mm, śruby M3x10 z obecnej, nakrętki T M3, klucz 2,5 mm.

![](instrukcja/03a.png)

Ustaw koniec szyny wzorcem, a środek siodłami. Dokręcaj **od środka na zewnątrz** i przesuwaj siodła razem z kluczem.


## 3b. Prawa szyna Y

Potrzebne: 1 × `rozstaw_szyn_A` (rozstaw A), 1 × `rozstaw_szyn_B` (rozstaw B), szyna MGN15 400 mm, śruby M3 i nakrętki T M3, klucz 2,5 mm.

![](instrukcja/03b.png)

Skręć obie listwy w jedną. Ma wejść **bez siły** z przodu, w środku i z tyłu. Wtedy dokręć szynę.


## 3c. Zderzaki przednie

Potrzebne: 2 × `zderzak_przod`, 2 × M3x16 niski łeb, 2 × nakrętka T M3, klucz 2 mm.

![](instrukcja/03c.png)

Załóż po jednym za przednim końcem każdej szyny.

> **Uwaga:** Zrób to teraz. Potem zasłonią je mocowania FL i FR.


## 4a. Szyny Z z przodu

Potrzebne: 1 × `wzorzec_szyn_Z_400` (klocek 39,5 / 63), 1 × `siodlo_szyny`, 2 szyny MGN15 400 mm, śruby M3, nakrętki T M3, klucz 2,5 mm.

![](instrukcja/04a.png)

Rama stoi na płaskim blacie, **bez nóżek**. Klocek leży na dolnym profilu wysokością 39,5 mm, a szyna stoi na nim. Siodło ustawia ją na środku słupka.


## 4b. Szyna Z z tyłu

Potrzebne: 1 × `wzorzec_szyn_Z_400` (klocek 39,5 / 63), 1 × `siodlo_szyny`, szyna MGN15 400 mm, śruby M3, nakrętki T M3, klucz 2,5 mm.

![](instrukcja/04b.png)

Teraz klocek stoi **na blacie** wysokością 63 mm. Dokręć szynę i wyjmij klocek.


# B. Oś Z: silniki




## 5a. Silniki do mocowań

Potrzebne: 1 × `Z_silnik_lewy` (Z1), 1 × `Z_silnik_tyl` (Z2), 1 × `Z_silnik_prawy` (Z3), 12 × M3x10 (podkładki: 1), klucz 2,5 mm.

![](instrukcja/05a.png)

Po 4 śruby na silnik. Tak samo Z1, Z2 i Z3.


## 5b. Z1 i Z3 do ramy

Potrzebne: 8 × M5x14 (podkładki: 2), 4 × M5x14 łeb kulisty (podkładki: 2), 12 × nakrętka T M5, klucz 4 mm, klucz 3 mm.

![](instrukcja/05b.png)

Wsuń od środka ramy i opuść na profil. Śruby **lekko**: dokręcisz je w kroku 12.

> **Uwaga:** Z boku tylko łeb kulisty. Na zwykły łeb z kluczem brakuje miejsca.


## 5c. Z2 z tyłu

Potrzebne: 4 × M5x14 (podkładki: 2), 4 × nakrętka T M5, klucz 4 mm.

![](instrukcja/05c.png)

2 śruby od góry i 2 od przodu. Też lekko.


# C. Napęd XY: gantry i przód




## Tuleje rolek: jak dociąć


Tuleje trzymają rolki na wysokości paska. Finalne zrób z **rurki Ø5×7 z aluminium albo mosiądzu** (zewnątrz 7, w środku 5–5,2 mm). Drukowane służą tylko do przymiarki.

| Miejsce | Między widełkami | Stos od dołu |
|---|---|---|
| T22, T23 | 17,3 | podkładka 1, **tuleja 1,6**, rolka 12, **tuleja 1,6**, podkładka 1 |
| G1, lewy uchwyt, tył | 34,95 | podkładka 1, rolka 13,5, **tuleja 19,4**, podkładka 1 |
| G2, lewy uchwyt, przód | 34,95 | podkładka 1, **tuleja 17,3**, rolka 12, **tuleja 3,6**, podkładka 1 |
| G3, prawy uchwyt, tył | 34,90 | podkładka 1, **tuleja 19,4**, rolka 13,5, podkładka 1 |
| G4, prawy uchwyt, przód | 34,90 | podkładka 1, **tuleja 3,6**, rolka 12, **tuleja 17,3**, podkładka 1 |

Potrzebujesz: 1,6 mm ×4, 3,6 mm ×2, 17,3 mm ×2, 19,4 mm ×2 i 12 podkładek M5 1 mm. Rurki schodzi 9 cm, z cięciem 10 cm. FL, FR, RL i RR mają koło na wale silnika, więc tulei nie mają.

### Jak zrobić
1. Utnij rurkę ok. 0,5 mm dłuższą.
2. Włóż ją w otwór `szablon_tulei` z właściwym wymiarem i spiłuj do równa z górą. Zdejmij zadziory.
3. Sprawdź suwmiarką. Dopuść ±0,1 mm.
4. Ułóż tuleje w szablonie. Służy też jako tacka przy składaniu.

### Jeśli rolka ma inną wysokość
- Zmierz jej wewnętrzny pierścień: **H**.
- T22 i T23: każda tuleja ma mieć (17,3 − **H** − 2) / 2.
- Uchwyty gantry: długą tuleję zostaw. O różnicę zmień krótką albo podkładkę po drugiej stronie rolki.
- Jeśli podkładka Ø10 ociera o zewnętrzny pierścień, daj między nią a rolkę krótki pierścień z rurki Ø7.
- Pasek nadal o 0,2 mm za wysoko lub za nisko: `tuleja_*_plus` i `_minus` to te same tuleje dłuższe i krótsze o 0,2 mm. Zamieniaj je parami.

### Dlaczego metal i dlaczego 0,5 Nm
Oś dokręcona 0,5 Nm ściska stos siłą ok. 500 N. Na tulei z ASA daje to 29 MPa, a ASA pełznie już od 2–3 MPa. Po kilku dniach rolka miałaby luz. Metal tego nie zauważy. Podkładka metalowa rozkłada nacisk na wydruku. Kleju do gwintów nie używaj przy ASA, bo może pękać.



## 6a. Tuleje i rolki, lewy uchwyt

Potrzebne: 1 × `uchwyt_gantry_lewy_v2` (lewy uchwyt), 2 rolki i 4 podkładki, 1 × `tuleja_19_4` (19,4), 1 × `tuleja_17_3` (17,3), 1 × `tuleja_3_6` (3,6), osie: obecne M5x50, klucz 4 mm.

![](instrukcja/06a.png)

**G1, tył**, od dołu: podkładka, rolka 13,5, tuleja 19,4, podkładka. **G2, przód**, od dołu: podkładka, tuleja 17,3, rolka 12, tuleja 3,6, podkładka.

> **Uwaga:** Najpierw zmierz belkę i rolki. Jeśli rolka ma inną wysokość, patrz „Tuleje: jak dociąć”.


## 6b. Tuleje i rolki, prawy uchwyt

Potrzebne: 1 × `uchwyt_gantry_prawy_v2` (prawy uchwyt), 2 rolki i 4 podkładki, 1 × `tuleja_19_4` (19,4), 1 × `tuleja_17_3` (17,3), 1 × `tuleja_3_6` (3,6), osie M5x55, albo obecne M5x50, klucz 4 mm.

![](instrukcja/06b.png)

**G3, tył**, od dołu: podkładka, tuleja 19,4, rolka 13,5, podkładka. **G4, przód**, od dołu: podkładka, tuleja 3,6, rolka 12, tuleja 17,3, podkładka.

> **Uwaga:** Kolejność jest odwrotna niż z lewej. Osie dokręć 0,5 Nm.


## 6c. Uchwyty na wózki

Potrzebne: 4 × M3x16 (podkładki: 2–3), prawy uchwyt: obecne śruby M3, klucz 2,5 mm.

![](instrukcja/06c.png)

Najpierw prawy uchwyt, na sztywno. Lewy na razie lekko.

> **Uwaga:** Śruba może wejść w wózek najwyżej 4 mm. Dłuższa go zniszczy.


## 6d. Belka z szyną X

Potrzebne: belka karbonowa z szyną X, obecne śruby przelotowe M5, klucz 4 mm.

![](instrukcja/06d.png)

Wsuń belkę i zostaw równy luz z obu końców. Przesuń gantry kilka razy na całej długości i **dopiero wtedy** dokręć lewy uchwyt.


## 7a. Koła na wały silników XY

Potrzebne: 1 × `przymiar_kola_22.5` (przymiar koła), 4 silniki XY, 4 koła GT2 20T, klucz do wkrętów koła.

![](instrukcja/07a_ok.png)
![](instrukcja/07a_zle.png)

Koło nałóż **piastą do silnika**. Postaw przymiar na czole silnika i dosuń koło do jego wargi. Dokręć wkręty.

> **Uwaga:** Zrób to dla wszystkich czterech silników. Po montażu nie ma dojścia do wkrętów.


## 7b. Silnik do FL

Potrzebne: 1 × `FL_mocowanie` (FL), 4 × M3x12 (podkładki: 1), klucz 2,5 mm.

![](instrukcja/07b.png)

Wał w dół, śruby od dołu.


## 7c. FL na ramę

Potrzebne: 2 × M5x14 (podkładki: 1), 4 × M5x16 (podkładki: 2), 6 × nakrętka T M5, 1 × `podkladka_M5_1_0` (pod stopkę), klucz 4 mm.

![](instrukcja/07c.png)

Przyłóż z lewej, 33 mm za miejscem docelowym, i przesuń do przodu. Pod stopkę daj 1 mm podkładek.


## 8a. Rolka T22 na stole

Potrzebne: 1 × `t022_blok` (T22), 2 × `tuleja_1_6` (1,6), 1 × M5x40, 2 × podkładka M5, 1 × nakrętka M5, klucz 4 mm.

![](instrukcja/08a.png)

Od dołu: podkładka, tuleja 1,6, rolka 12, tuleja 1,6, podkładka. Rolka ma się kręcić, ale nie latać w górę i w dół.

> **Uwaga:** Oś tylko 0,5 Nm.


## 8b. T22 na ramę

Potrzebne: 2 × M5x14 (podkładki: 1), 1 × M5x16 łeb kulisty, 3 × nakrętka T M5, klucz 4 mm, klucz 3 mm.

![](instrukcja/08b.png)

Wsuń od środka drukarki. Dwie śruby od góry, jedna w słupek.


## 9a. FR bez silnika

Potrzebne: 1 × `FR_mocowanie` (FR), 3 × M5x14 (podkładki: 2), 2 × M5x20 (podkładki: 4), 5 × nakrętka T M5, klucz 4 mm.

![](instrukcja/09a.png)

Przyłóż z prawej, 30 mm wyżej, i opuść. 3 × M5x14 z zewnątrz, 2 × M5x20 od środka.

> **Uwaga:** Kolejność 9a–9d jest ważna. Części się zasłaniają.


## 9b. Rolka T23 na stole

Potrzebne: 1 × `t023_blok` (T23), 2 × `tuleja_1_6` (1,6), 1 × M5x40, 2 × podkładka M5, 1 × nakrętka M5, klucz 4 mm.

![](instrukcja/09b.png)

Taki sam stos jak w T22: podkładka, tuleja 1,6, rolka 12, tuleja 1,6, podkładka.

> **Uwaga:** Oś tylko 0,5 Nm.


## 9c. T23 na ramę

Potrzebne: 2 × M5x12 (podkładki: 1), 1 × M5x14 (podkładki: 2), 3 × nakrętka T M5, podkładki do wypełnienia szpary przy słupku, klucz 4 mm.

![](instrukcja/09c.png)

Wsuń od środka. 2 × M5x12 w słupek, 1 × M5x14 w profil Y.

> **Uwaga:** Szparę przy słupku wypełnij podkładkami. Bez nich T23 ugina się pięć razy bardziej.


## 9d. Silnik FR

Potrzebne: 4 × M3x12 (podkładki: 1), klucz 2,5 mm.

![](instrukcja/09d.png)

Silnik z kołem włóż od środka i z góry. Śruby od dołu.


# B. Oś Z: łożyska, ramiona, śruby




## 10. Górne łożyska

Potrzebne: 1 × `Z_lozysko_lewe` (Z1), 1 × `Z_lozysko_tyl` (Z2), 1 × `Z_lozysko_prawe` (Z3), 6 × M5x14 (podkładki: przód 1, tył 2), 6 × nakrętka T M5, 3 × łożysko 608, klucz 4 mm.

![](instrukcja/10.png)

Wciśnij łożyska i wsuń uchwyty od środka. Dokręć lekko.

> **Uwaga:** Z3 dopiero po T23, inaczej T23 nie wejdzie.


## 11a. Kołki w ramiona

Potrzebne: 1 × `Z_ramie_lewe_400` (Z1), 1 × `Z_ramie_tyl_400` (Z2), 1 × `Z_ramie_prawe_400` (Z3), 6 × kołek Ø5×20, klej epoksydowy.

![](instrukcja/11a.png)

Po 2 kołki na ramię. Mają leżeć w rowkach na całej długości i na tej samej wysokości.

> **Uwaga:** Okrągłe gniazdo między kołkami zostaje **puste**. Było na magnes, który nie jest potrzebny.


## 11b. Nakrętki Tr8

Potrzebne: 6 × M5x30 (podkładki: przód 1, tył 2), 6 × nakrętka M5, 3 × nakrętka Tr8x8, klocek, klucz 4 mm.

![](instrukcja/11b.png)

Po 2 śruby na ramię. Na razie lekko, żeby nakrętka ustawiła się do śruby.


## 11c. Ramiona na wózki

Potrzebne: 12 × M3x10 (podkładki: 2), klucz 2,5 mm.

![](instrukcja/11c.png)

Po 4 śruby na wózek.

> **Uwaga:** Koniecznie z 2 podkładkami. Gwint wózka ma tylko 4 mm.


## 12a. Śruby Tr8 i sprzęgła

Potrzebne: 3 × śruba Tr8x8 400 mm, 3 × sprzęgło 5/8, klucz do wkrętów sprzęgła.

![](instrukcja/12a.png)

Wsuń śrubę od góry przez łożysko i wkręć w nakrętkę. Nad łożyskiem potrzebujesz 41 cm miejsca.


## 12b. Śruba stoi na wale silnika

Potrzebne: klucz 4 mm.

![](instrukcja/12b.png)

Opuść śrubę, aż **stanie na wale**. Wtedy dokręć sprzęgło. Zjedź ramieniem na dół i dokręć mocowanie silnika, wjedź na górę i dokręć łożysko oraz nakrętkę Tr8.

> **Uwaga:** Sprzęgło nie może nieść stołu: rozciągnie się i stół będzie pływał. Śruba nie może się wyginać.


# F. Nóżki




## 13a. Stopa na stole

Potrzebne: 4 × `nozka_dolna`, 4 × `nozka_wkladka_TPU` (wkładka), 4 × M5x45, 8 × nakrętka M5, klucz 4 mm, klucz 8 mm.

![](instrukcja/13a.png)

Śruba od spodu, nakrętka blokuje ją w stopie. Wklej wkładkę. Druga nakrętka to kontra, na razie luźna.


## 13b. Nóżki do ramy

Potrzebne: 4 × `nozka_gorna` (N), 16 × M5x16 (podkładki: 2), 4 × nakrętka M5, 16 × nakrętka T M5, klucz 4 mm.

![](instrukcja/13b.png)

Połóż ramę na boku. Wciśnij nakrętkę w `nozka_gorna`, przykręć ją i wkręć stopę.

> **Uwaga:** Wypoziomuj trzema nóżkami, czwartą doprowadź do styku. Potem dokręć kontry.


# C. Napęd XY: tył i krańcówki




## 14a. Nakrętki we wsporniki

Potrzebne: 1 × `RL_wspornik_zewn` (RL Z), 1 × `RL_wspornik_wewn` (RL W), 1 × `RR_wspornik_zewn` (RR Z), 1 × `RR_wspornik_wewn` (RR W), 8 × nakrętka M5.

![](instrukcja/14a.png)

Po 2 nakrętki w każdy wspornik, od spodu.

> **Uwaga:** Zrób to przed przykręceniem. Potem od spodu nie ma dojścia.


## 14b. Wsporniki RL

Potrzebne: 8 × M5x14 (podkładki: 2), 8 × nakrętka T M5, klucz 4 mm.

![](instrukcja/14b.png)

RL Z od zewnątrz, RL W od środka. Dociskaj najpierw do profilu Y.


## 14c. Wsporniki RR

Potrzebne: 8 × M5x14 (podkładki: 2), 8 × nakrętka T M5, klucz 4 mm.

![](instrukcja/14c.png)

Prawa strona to lustro lewej.


## 15a. Silnik na sanie

Potrzebne: 1 × `RL_sanie` (RL), 1 × `RR_sanie` (RR), 8 × M3x12 (podkładki: 1), 4 × nakrętka M5, klucz 2,5 mm.

![](instrukcja/15a.png)

Wciśnij po 2 nakrętki naciągu w gniazda sań. Przykręć silnik z kołem, wał w dół.


## 15b. Kierunek sań

![](instrukcja/15b_ok.png)
![](instrukcja/15b_zle.png)

Strzałka na saniach patrzy **do przodu drukarki**.

> **Uwaga:** Odwrotnie założone sanie też wejdą, ale nie da się napiąć paska.


## 15c. Śruby sań

Potrzebne: 8 × M5x35 (podkładki: 1), 4 × M5x45, klucz 4 mm.

![](instrukcja/15c.png)

Na stronę: 4 śruby blokady od góry i 2 śruby naciągu od tyłu. Wszystkie luźno, wskaźnik na 0. RR tak samo.


## 16a. Krańcówki X i Y

Potrzebne: 1 × `uchwyt_krancowek_XY` (XY), 2 × M5x14 (podkładki: 2), 4 × M2.5x16, 4 × nakrętka M2,5, 2 × nakrętka T M5, klucz 4 mm, klucz 2 mm.

![](instrukcja/16a.png)

Uchwyt na bok lewego profilu Y, przy tylnym słupku. Naciśnij obie krańcówki palcem: mają kliknąć.


## 16b. Zderzaki i prowadnica wiązki

Potrzebne: 4 × `zderzak_tyl_TPU` (zderzak tylny), 1 × `prowadnica_wiazki_PTFE` (prowadnica), 2 × M5x12 (podkładki: 1), 2 × nakrętka T M5, klucz 4 mm, klej.

![](instrukcja/16b.png)

Zderzaki przyklej przy tylnych wspornikach. Prowadnicę przykręć na górną tylną belkę.


# D. Stół




## Jak działa stół


**Stół leży na trzech kulach.** Każda kula siedzi w rowku z dwóch kołków. Trzy kule w trzech rowkach mają tylko jedno możliwe położenie, więc stół po zdjęciu wraca dokładnie w to samo miejsce.

**Rowki celują w środek stołu.** Nagrzana rama rośnie. Kule przesuwają się wtedy wzdłuż rowków, a rama się nie wygina.

**Trzy silniki Z poziomują stół.** Podnoszą każdy róg osobno, a kule pozwalają mu się przechylić. Robi to `Z_TILT_ADJUST`.

**Sprężyny trzymają stół na kulach.** Każda ciągnie siłą ok. 4 kg w dół. Bez nich stół podskoczy przy szybkim ruchu.

| Część | Po co |
|---|---|
| 3 kule Ø10 w `Z_kula_*` | podpierają ramę stołu |
| 6 kołków Ø5×20 w ramionach | robią trzy rowki |
| 3 szpilki M5 ze sprężyną | dociskają stół do kul |
| 4 śruby M3 ze sprężynami | trzymają płytę grzewczą nad ramą |
| `tulejka_stolu`, 1 szt. | jeden stały punkt płyty, w lewym przednim rogu |

**Magnesy nie są potrzebne.** Sprężyny trzymają mocniej, a magnes słabnie od ciepła. Gniazda Ø10 w ramionach zostaw puste. Części przez to się nie zmieniły, `Z_kula_*` też nie.



## 17a. Trzy rowki, jeden środek

![](instrukcja/17a.png)

Tak ma to wyglądać z góry po założeniu kul.


## 17b. Kula na dwóch kołkach

![](instrukcja/17b.png)

Kula dotyka obu kołków i **niczego więcej**. Gniazdo pod nią jest puste.

> **Uwaga:** Klej na wierzchu kołka albo kuli podniesie róg stołu. Zetrzyj go od razu.


## 17c. Co leży na czym

![](instrukcja/17z.png)

Kolejność od dołu, jeden róg z przodu. Numery to kolejność składania.


## 17d. Rama stołu

Potrzebne: 4 × `Z_naroznik_stolu` (narożnik), 8 × M5x12 (podkładki: 1), 8 × nakrętka T M5, profile 2020: 2 × 300 i 2 × 260 mm, klucz 4 mm.

![](instrukcja/17c.png)

Skręć na płaskim blacie. Przekątne **424,3 mm**, różnica najwyżej 0,5 mm.

> **Uwaga:** Połóż ramę na szybie. Jeśli się kołysze, poluzuj i dociśnij jeszcze raz.


## 17e. Kule pod ramę

Potrzebne: 1 × `Z_kula_lewa` (lewa), 1 × `Z_kula_prawa` (prawa), 1 × `Z_kula_tyl` (tylna), 1 × `wzorzec_kuli_123.0` (wzorzec 123,0), 3 × kula Ø10, 3 × M5x12 (podkładki: 1), 3 × nakrętka T M5, klucz 4 mm, klej epoksydowy.

![](instrukcja/17d.png)

Wklej kule w gniazda. Dwa przednie uchwyty ustaw równo z rogiem ramy, tylny wzorcem 123,0. Przykręć każdy jedną śrubą.

> **Uwaga:** Przed klejeniem odtłuść kulę i gniazdo.


## 17f. Szpilki docisku

Potrzebne: 3 × szpilka M5, 65 mm, 3 × nakrętka T M5, 3 × podkładka M5, 3 × nakrętka M5, klucz 8 mm.

![](instrukcja/17e.png)

Wkręć szpilkę w nakrętkę T na **4,5 mm**. Zablokuj ją podkładką i nakrętką w zagłębieniu `Z_kula_*`.

> **Uwaga:** Zrób to przed opuszczeniem ramy na ramiona.


## 17g. Rama na trzy kule

![](instrukcja/17f.png)

Ustaw ramiona na jednej wysokości i opuść ramę prosto w dół. Dociśnij po kolei każdy róg: **nic nie może się kołysać**.


## 18a. Sprężyny docisku

Potrzebne: 3 × sprężyna Ø10×25, 3 × podkładka M5, 3 × nakrętka M5 samohamowna, klucz 8 mm.

![](instrukcja/17g.png)

Nałóż na szpilkę od spodu ramienia: sprężynę, podkładkę, nakrętkę samohamowną. Dokręcaj, aż sprężyna będzie miała długość **L**. Wszystkie trzy tak samo.

> **Uwaga:** **L bez wagi:** postaw sprężynę na stole, na nią deseczkę i 4 litry wody (4 kg), zmierz długość. Zielona narzędziowa 10×25 ma wtedy ok. 21 mm. Do niej użyj pręta M4 zamiast M5.


## 18b. Gotowy róg

![](instrukcja/18a.png)

Tak wygląda przedni lewy róg. Sprawdź palcem: szpilka nie ociera o ramię.


## 18c. Płyta grzewcza

Potrzebne: 1 × `tulejka_stolu`, płyta 310×310, 4 śruby M3, 4 sprężyny, 4 nakrętki M3, klucz 2 mm.

![](instrukcja/17i.png)

Sprężyny między ramą a płytą. Trzy śruby ściśnij o ok. 1/3 sprężyny, czwartą tylko do styku.

> **Uwaga:** Tulejka tylko w **lewym przednim** rogu.


## 18d. Jeden punkt stały, trzy ruchome

![](instrukcja/17h_ok.png)
![](instrukcja/17h_ruch.png)

Z lewej róg z tulejką, z prawej pozostałe trzy. Płyta nagrzana o 80 °C rośnie ok. 0,4 mm i przesuwa się w luźnych otworach.

> **Uwaga:** Tulejka w każdym rogu wygnie płytę przy grzaniu.


## Pierwsze poziomowanie stołu


Zrób to po pierwszym uruchomieniu, czyli po kroku 25.

1. Zmierz suwmiarką odstęp płyty od ramy w 4 rogach. Różnica najwyżej **0,3 mm**.
2. Wpisz offset BLTouch w Klipperze: ok. +20 mm w X, 0 w Y. Zmierz dokładnie u siebie.
3. `G28`, potem `PROBE_CALIBRATE` i kartka papieru. Zapisz: `SAVE_CONFIG`.
4. `Z_TILT_ADJUST`. Zejście poniżej 0,025 mm oznacza sukces.
5. Jeszcze raz `G28 Z`, potem `BED_MESH_CALIBRATE` 7×7.
6. **Duże wydruki:** nagrzej stół, czekaj 15–20 minut i dopiero wtedy powtórz punkty 4 i 5.

Rób `Z_TILT_ADJUST` przed każdym wydrukiem. Siatkę wystarczy odnowić po zmianach mechaniki.

### Typowe błędy

| Objaw | Przyczyna | Co zrobić |
|---|---|---|
| `Z_TILT_ADJUST` z każdą próbą gorzej | zła kolejność silników w `printer.cfg` | kolejność: przód-lewy, tył, przód-prawy |
| Pomiar skacze o więcej niż 0,02 mm | stół nie siedzi na kulach | sprawdź klej na kołkach i sprężyny |
| Stół kołysze się pod palcem | kołki na różnej wysokości albo za słaba sprężyna | wciśnij kołki do dna rowka, zmierz długość L |
| Siatka wygląda jak siodło | płyta naciągnięta czterema śrubami | poluzuj czwartą śrubę do styku |
| Pierwsza warstwa zmienia się po nagrzaniu | siatka zrobiona na zimno | nagrzewaj 15–20 minut przed siatką |
| Tył opada z tygodnia na tydzień | tylne ramię pełznie | ramię musi mieć 100% wypełnienia; jeśli nie pomaga, zrób je z aluminium |
| Stół opada po wyłączeniu silników | śruba Tr8x8 nie hamuje sama | normalne; opuść stół na dół przed wyłączeniem |



# E. Głowica




## 19a. Dociski paska

Potrzebne: 1 × `docisk_lewy` (lewy), 1 × `docisk_prawy` (prawy), 8 × M3x8 łeb kulisty, klucz 2 mm.

![](instrukcja/19a.png)

Po 4 śruby na docisk, 0,4–0,5 Nm.

> **Uwaga:** Zrób to przed założeniem głowicy.


## 19b. Głowica

Potrzebne: obecna głowica z BLTouch i jej śruby.

![](instrukcja/19b.png)

Mocowanie głowicy i BLTouch zostaje bez zmian.


# F. Płaskowniki




## 20a. Płaskowniki na bokach

Potrzebne: 8 × M5x12 (podkładki: razem 4), 8 × nakrętka T M5, stal 20×3: 3 × 679 mm, 1 × 653 mm, otwory Ø5,5, klucz 4 mm.

![](instrukcja/20a.png)

Na każdym boku jeden płaskownik leży na ramie, a drugi krzyżuje się z nim na 3 podkładkach. Otwory: 30 mm od dołu ramy i 448 mm u góry. Prawy na dystansie ma przedni górny otwór na 405 mm.

> **Uwaga:** Zmierz rozstaw na gotowej ramie, zanim wywiercisz drugi otwór: 659 mm, a w krótszym 633 mm.


## 20b. Płaskownik z tyłu

Potrzebne: 2 × M5x12 (podkładki: 4), 2 × nakrętka T M5, stal 20×3, 679 mm, otwory co 659, klucz 4 mm.

![](instrukcja/20b.png)

Od lewego słupka na dole do prawego u góry. Dokręcaj, gdy przekątne ramy się zgadzają.

> **Uwaga:** Najpierw załóż dystanse zasilaczy z kroku 22a. Rogi płaskownika zetnij równo ze słupkiem.


# G. Elektronika i kable




## 21. Pętla kabli stołu

Potrzebne: 1 × `stol_petla_staly` (stały), 1 × `stol_petla_ruchomy` (ruchomy), 4 × M5x12 (podkładki: 2), 4 × nakrętka T M5, klucz 4 mm.

![](instrukcja/21.png)

Ruchoma część kabli ma 350 mm. Przejedź ręką całą wysokość Z: kabel nie może się naciągać.


## 22a. Dystanse za płaskownik

Potrzebne: 2 × `zasilacz_dystans_20` (dystans), śruby w kroku 22b.

![](instrukcja/22a.png)

Włóż dystanse na środkowy słupek, zanim założysz tylny płaskownik.


## 22b. Uchwyty elektroniki

Potrzebne: 1 × `taca_Octopus_Max_EZ` (OCTOPUS), 1 × `plytka_Raspberry_Pi4` (PI), 1 × `zasilacz_5V_polka` (5V), 2 × `zasilacz_wspornik_L` (PSU L), 2 × `zasilacz_wspornik_P` (PSU P), 6 × M5x12, 4 × M5x14, 2 × M5x20, 2 × M5x30, 2 × M5x35, 16 × nakrętka T M5, klucz 4 mm.

![](instrukcja/22b.png)


| Uchwyt | Śruby | Pod łbem | Pod uchwytem |
|---|---|---|---|
| OCTOPUS / PI | 4 / 2 × M5x12 | 2 | – |
| 5V | 2 × M5x14 | 1 | 3 |
| 24 V: PSU P / PSU L | 2 × M5x14 / 2 × M5x30 | 1 | – / dystans |
| 48 V: PSU P / PSU L | 2 × M5x20 / 2 × M5x35 | 4 / 3 | 3 / 3 i dystans |



## 23. Elektronika

Potrzebne: 1 × `wentylatory_4x4010` (FAN), 4 × M5x16, 4 × nakrętka M5, 4 × M3x8, 4 × M2.5x10, taśma lub rzep 20 mm do zasilaczy, klucz 4 mm, klucz 2,5 mm, klucz 2 mm.

![](instrukcja/23.png)

Zasilacz stoi na półce i trzyma go taśma. Nie zasłoń jego wentylatora. Lista kabli: `raport/ETAP_8_kable_elektronika.md`.

> **Uwaga:** **230 V zleć elektrykowi.** PE do zasilaczy, ramy i płyty stołu. Zmierz zimną grzałkę: poniżej 2,4 Ω potrzebny jest moduł MOSFET i bezpiecznik 15 A. Zworki 48 V tylko w gniazdach 1, 2, 4 i 9.


# H. Paski




## 24a. Pętla A, dolna

Potrzebne: pasek GT2 9 mm.

![](instrukcja/24a.png)

Zacisk, G1, RL, T22, FR, G4, zacisk. Środek paska ok. 516 mm od dołu ramy.


## 24b. Pętla B, górna

Potrzebne: pasek GT2 9 mm.

![](instrukcja/24b.png)

Zacisk, G3, RR, T23, FL, G2, zacisk. Środek paska ok. 533 mm od dołu ramy.

> **Uwaga:** Pasek ma biec na jednej wysokości ±0,3 mm. Różnicę usuń drukowanymi podkładkami 0,4 i 0,6 mm.


## 24c. Zęby w zacisku

Potrzebne: 4 × `klin_paska`, 4 opaski 2,5 mm.

![](instrukcja/24c_ok.png)
![](instrukcja/24c_zle.png)

Z lewej **dobrze**, z prawej **źle**. Włóż pasek zębami w rowki, wsuń klin od tyłu i zaciągnij opaskę wokół klina i paska.

> **Uwaga:** Zęby idą po kołach silników, T22, T23, G2 i G4. Tylne rolki G1 i G3 dotyka grzbiet, więc tam pasuje gładka. W modelu było odwrotnie, sprawdź u siebie.


# I. Pierwsze uruchomienie




## 25. Pierwsze uruchomienie


**Trzymaj rękę na wyłączniku.**

1. Przesuń gantry i stół ręką do obu końców. Nic nie może ocierać.
2. `QUERY_ENDSTOPS`: naciśnij każdą krańcówkę palcem.
3. `BLTOUCH_DEBUG COMMAND=pin_down`, potem `pin_up`, potem `QUERY_PROBE`.
4. Kierunki, **z paskami zdjętymi z kół**: `STEPPER_BUZZ` dla każdego silnika. Oba silniki jednej pętli (RL i FR, RR i FL) kręcą się w tę samą stronę, patrząc z góry.
5. Po bazowaniu sprawdź `DUMP_TMC`: prąd czterech silników XY ma być jednakowy.
6. Ruch o 10 mm przy 20 mm/s, potem bazowanie Y i X.
7. Naciąg pasków: serwis S1.
8. Poziomowanie: koniec części D.

Zmiany w `printer.cfg` są w `printer_cfg_propozycje.txt`.

**Limity na start:** `max_accel` 3000, `max_velocity` 300, `square_corner_velocity` 5. Input shaper zmierz na docelowych nóżkach i z płaskownikami.



# S. Serwis




## S1. Naciąg pasków

Potrzebne: klucz 4 mm, telefon z pomiarem częstotliwości.

![](instrukcja/S1_naciag.png)

1. Poluzuj o pół obrotu 4 śruby blokady od góry.
2. Dokręcaj obie śruby naciągu od tyłu po równo, po ćwierć obrotu.
3. Szarpnij **przedni poprzeczny odcinek** paska: ma dać **50 Hz**. Sanie RL napinają pętlę A, RR pętlę B.
4. Dokręć blokadę i zmierz jeszcze raz.

> **Uwaga:** Pętle mogą różnić się najwyżej o 1 Hz. Powyżej 55 Hz nie napinaj.


## S1b. Co dzieje się w środku

![](instrukcja/S1b.png)

Śruba ciągnie nakrętkę w saniach, więc sanie z silnikiem jadą do tyłu. Wspornik stoi.

> **Uwaga:** Z przyszłą pleksą zostaw za śrubami zdejmowany panel albo 4 otwory Ø10.


## S2. Podziałka

![](instrukcja/S2_podzialka.png)

Rowek na saniach pokazuje przesunięcie w milimetrach. Zapisz odczyt obu stron po udanym naciągu. Gdy kończy się skala, skróć pasek w zacisku.


## S3. Wymiana paska

Potrzebne: 4 × `klin_paska`, opaski 2,5 mm, taśma, klucz 4 mm.

![](instrukcja/S3_klin_paska.png)

1. Zapisz podziałkę, poluzuj blokadę i dosuń sanie do 0.
2. Przetnij opaski i wysuń kliny. Głowica i dociski zostają.
3. Sklej nowy pasek ze starym i przeciągnij całą pętlę. Zęby jak w kroku 24c.
4. Naciąg według S1, potem nowy pomiar input shapera.


## S4. Wymiana rolki

Potrzebne: klucz 4 mm.

![](instrukcja/S4_rolka_T23.png)

- **T23:** poluzuj pasek, wykręć oś od góry, wyjmij rolkę.
- **T22:** odkręć 3 śruby, wyjmij blok i wymień rolkę na stole.
- **Gantry:** poluzuj pasek i wyjmij oś z uchwytu.

> **Uwaga:** Ułóż tuleje i podkładki w `szablon_tulei`, w kolejności wyjmowania. Ustawiają wysokość paska.


## S5. Wymiana silnika

Potrzebne: klucz 4 mm, klucz 2,5 mm.

![](instrukcja/S5_silnik_FR.png)

| Silnik | Co odkręcić |
|---|---|
| FR (rysunek) | 4 × M3 od dołu, silnik wychodzi do środka |
| FL | T22 (3 śruby), potem 4 × M3 od dołu |
| RL, RR | 4 śruby blokady i 2 naciągu, sanie wychodzą do przodu z silnikiem |
| Z1, Z2, Z3 | sprzęgło i śruby mocowania, silnik wychodzi z mocowaniem do środka |

> **Uwaga:** Najpierw wyłącz zasilanie, odłącz przewód i poluzuj pasek. Koło ustaw przymiarem z kroku 7a.


## S6. Elektronika

Potrzebne: klucz 4 mm.

![](instrukcja/S6_plyta_wentylatorow.png)

Płytę wentylatorów zdejmujesz bez odpinania sterowników. Zostaw zapas przewodu.

> **Uwaga:** Wyłącz zasilanie i odczekaj, aż zgasną diody.


## S7. Przegląd i objawy


| Kiedy | Co sprawdzić |
|---|---|
| Po dobie i po 5 h druku | wszystkie M5 w wydrukach, blokada sań, naciąg |
| Co 50 h | naciąg 50 Hz, odczyt podziałki, wkręty kół |
| Co 100 h | luz wałów silników XY: porusz kołem na boki, nie może stukać; rolki; pył z paska |
| Co 200 h | długość trzech sprężyn docisku, smar w wózkach i na śrubach Tr8 |
| Po każdej zmianie mechaniki | input shaper od nowa |

Terminy to moja propozycja, nie dane producentów.

| Objaw | Najpierw sprawdź |
|---|---|
| Fala na ścianie co 2 mm | koła, rolki T22 i T23, wysokość paska |
| Warstwa przesunięta | wkręty kół, naciąg, prąd silników |
| Echo przy rogach | naciąg, płaskowniki, nowy pomiar input shapera |
| Nierówna pierwsza warstwa | tabela błędów w części D |

### Śruby inne niż M5 i dlaczego

| Śruba | Szt. | Dlaczego |
|---|---|---|
| M3x12 / M3x10 | 16 / 24 | gwint silników i wózków Z |
| M3x16 | 4 | lewy uchwyt gantry na wózku |
| M3x8 ISO 7380 | 8 | tulejki w płycie głowicy |
| M3x16 niski łeb | 2 | zderzaki przednie |
| M2,5x16 / M2,5x10 | 4 / 4 | krańcówki / Raspberry Pi |
| M3x8 | 4 | Octopus |
| M3x16 lub M3x18 | 12–16 | wentylatory 4010, nie ma ich na rysunku śrub |

M5x14 z łbem walcowym bywa trudniej dostępna. Zamiennik: M5x16 i **2 podkładki więcej**.

