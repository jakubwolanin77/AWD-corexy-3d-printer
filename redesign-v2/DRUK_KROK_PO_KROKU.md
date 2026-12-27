# Druk krok po kroku

To ten sam rozdział co w `INSTRUKCJA_MONTAZU.pdf`. Płyty pomiarowe leżą w `druk/POMIARY`, reszta w `druk/PLA`, `druk/ASA` i `druk/TPU`.

## Druk na P2S: ustawienia

> **Druk mocowań jest wstrzymany.** Teraz drukuj tylko `druk/POMIARY/POMIARY_1`. Płyty PLA 2–12, ASA i TPU zmienią się po Twoich pomiarach.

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


> **Druk mocowań jest wstrzymany.** Teraz drukuj tylko `druk/POMIARY/POMIARY_1`. Płyty PLA 2–12, ASA i TPU zmienią się po Twoich pomiarach.

**Kolejność**

1. `druk/POMIARY`: płyta 1, ok. 1 h 32 min, 43 g PLA. Płyta 2 to te same szablony co PLA 1.
2. Pomiar według `POMIARY_INSTRUKCJA.pdf`. Wyniki wpisujesz do `POMIARY_formularz.xlsx`.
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

![](druk/rysunki/A1_1.png)


**Plik:** `PLA_1_Szablony_belki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 0:11. **Filament:** 4 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** brak.



**Części:** `szablon_belki_lewy`, `szablon_belki_prawy`

**Sprawdź:** Przyłóż rantami do końca i boku belki, z obu stron. Zapisz odczyt środka każdego otworu. Długość belki: zaznacz z obu stron kreskę 50 mm, zmierz odległość kresek i dodaj 100 mm.

**Dalej:** Masz 4 odczyty i długość.


### PLA 2. Zacisk paska

![](druk/rysunki/A2_1.png)


**Plik:** `PLA_2_Zacisk_paska.3mf`

**Płyt w pliku:** 1. **Sztuk:** 6. **Czas:** 0:45. **Filament:** 8 g.

**Ustawienia:** warstwa 0,12 mm, 3 obrysy, wypełnienie 100%.

**Podpory:** brak.



**Części:** `docisk_lewy`, `docisk_prawy`, `klin_paska` ×4

**Sprawdź:** Przykręć docisk do płyty głowicy, włóż pasek zębami w rowki i wsuń klin. Zapisz, czy zęby pasują i czy M3 trafia w tulejki.

**Dalej:** Pasek nie wysuwa się przy mocnym pociągnięciu ręką.


## PLA 3 i PLA 4

### PLA 3. Narożnik ramy, pierwszy z czterech

![](druk/rysunki/A3_1.png)


**Plik:** `PLA_3_Naroznik_ramy.3mf`

**Płyt w pliku:** 1. **Sztuk:** 1. **Czas:** 4:50. **Filament:** 138 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** niebieskie na rysunku.



**Części:** `narozny_3x90`

**Sprawdź:** Zmierz kątownikiem stalowym szczelinę na 100 mm w każdej z 3 płaszczyzn.

**Dalej:** Szczelina najwyżej 0,1 mm. Ten narożnik zostaje jako przyrząd.


### PLA 4. Uchwyt krańcówek

![](druk/rysunki/A4_1.png)


**Plik:** `PLA_4_Uchwyt_krancowek.3mf`

**Płyt w pliku:** 1. **Sztuk:** 1. **Czas:** 1:09. **Filament:** 28 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** niebieskie na rysunku.



**Części:** `uchwyt_krancowek_XY`

**Sprawdź:** Załóż na lewy profil Y z krańcówkami. Zapisz rozstaw ich otworów (założyłem 9,5 mm).

**Dalej:** Obie krańcówki klikają.


## PLA 5 i PLA 6

### PLA 5. Mocowanie FL

![](druk/rysunki/A5_1.png)


**Plik:** `PLA_5_FL_mocowanie.3mf`

**Płyt w pliku:** 1. **Sztuk:** 1. **Czas:** 2:02. **Filament:** 49 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** niebieskie na rysunku.



**Części:** `FL_mocowanie`

**Sprawdź:** Załóż na lewy przedni róg ramy z silnikiem. Zapisz luz na profilu, przejście M5 i dojście klucza.

**Dalej:** Część leży płasko, silnik wchodzi.


### PLA 6. Komplet RL

![](druk/rysunki/A6_1.png)


**Plik:** `PLA_6_Komplet_RL.3mf`

**Płyt w pliku:** 1. **Sztuk:** 3. **Czas:** 3:29. **Filament:** 97 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** niebieskie na rysunku.



**Części:** `RL_sanie`, `RL_wspornik_zewn`, `RL_wspornik_wewn`

**Sprawdź:** Załóż na lewy tylny róg i przesuń sanie. Sprawdź gniazda nakrętek M5 i wysokość koła względem paska.

**Dalej:** Sanie chodzą równo na całej podziałce.


## PLA 7 i PLA 8

### PLA 7. Uchwyty gantry

![](druk/rysunki/A7_1.png)


**Plik:** `PLA_7_Uchwyty_gantry_po_szablonie_belki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 3:29. **Filament:** 100 g.

**Ustawienia:** warstwa 0,2 mm, 3 obrysy, wypełnienie 15%.

**Podpory:** niebieskie na rysunku.



**Części:** `uchwyt_gantry_lewy_v2`, `uchwyt_gantry_prawy_v2`

**Sprawdź:** **Dopiero po pomiarze belki.** Załóż na wózki z belką i rolkami. Zapisz luz belki, trafienie M5 i wysokość rolek.

**Dalej:** Nic nie trzeba dociskać siłą.


### PLA 8. Tuleje do próby

![](druk/rysunki/A8_1.png)


**Plik:** `PLA_8_Tuleje_do_proby.3mf`

**Płyt w pliku:** 1. **Sztuk:** 26. **Czas:** 0:48. **Filament:** 5 g.

**Ustawienia:** warstwa 0,12 mm, 3 obrysy, wypełnienie 100%.

**Podpory:** brak.



**Części:** `tuleja_1_6` ×4, `tuleja_3_6` ×2, `tuleja_17_3` ×2, `tuleja_19_4` ×2, `tuleja_1_6_plus` ×2, `tuleja_1_6_minus` ×2, `tuleja_3_6_plus` ×2, `tuleja_3_6_minus` ×2, `tuleja_17_3_plus` ×2, `tuleja_17_3_minus` ×2, `tuleja_19_4_plus` ×2, `tuleja_19_4_minus` ×2

**Sprawdź:** Złóż stosy z rozdziału „Tuleje rolek” w uchwytach z płyty 7.

**Dalej:** Rolki kręcą się bez luzu góra–dół. Wtedy tnij rurkę.


## PLA 9 i PLA 10

### PLA 9. Małe przymiary i szablon tulei

![](druk/rysunki/A9_1.png)


**Plik:** `PLA_9_Male_przymiary_i_szablon_tulei.3mf`

**Płyt w pliku:** 1. **Sztuk:** 6. **Czas:** 5:31. **Filament:** 142 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** brak.



**Części:** `wzorzec_szyn_Z_400`, `przymiar_kola_22.5`, `wzorzec_konca_szyny_Y_31.5`, `szablon_tulei`, `wzorzec_kuli_123.0`, `wzorzec_slupka_205.2`

**Sprawdź:** Suwmiarką: 39,5 i 63,0; 22,5; 31,5; 123,0 mm. Otwory szablonu tulei: 1,6 / 3,6 / 17,3 / 19,4 głębokości.

**Dalej:** Odchyłka najwyżej 0,1 mm. Kroki 2, 3, 4, 7, 17.


### PLA 10. Narożniki ramy, pozostałe 3

![](druk/rysunki/A10_1.png)


**Plik:** `PLA_10_Narozniki_ramy_pozostale_3.3mf`

**Płyt w pliku:** 1. **Sztuk:** 3. **Czas:** 14:30. **Filament:** 412 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** niebieskie na rysunku.



**Części:** `narozny_3x90` ×3

**Sprawdź:** Kątownik, jak przy pierwszym narożniku.

**Dalej:** Komplet 4 szt. do kroku 1.


## PLA 11 i PLA 12

### PLA 11. Wzorce wysokości i siodła

![](druk/rysunki/A11_1.png)


**Plik:** `PLA_11_Wzorce_wysokosci_i_siodla.3mf`

**Płyt w pliku:** 1. **Sztuk:** 6. **Czas:** 10:05. **Filament:** 279 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** brak.



**Części:** `wysokosc_X_100.00` ×2, `wysokosc_Y_118.50` ×2, `siodlo_szyny` ×2

**Sprawdź:** Suwmiarką: 100,00 i 118,50 mm. Obie sztuki każdej pary muszą być równe.

**Dalej:** Różnica w parze najwyżej 0,05 mm. Kroki 2, 3 i 4.


### PLA 12. Listwy rozstawu szyn, po przekątnej

![](druk/rysunki/A12_1.png)


**Plik:** `PLA_12_Listwy_rozstawu_szyn_po_przekatnej.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 5:44. **Filament:** 152 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** brak.



**Części:** `rozstaw_szyn_A`, `rozstaw_szyn_B`

**Sprawdź:** Skręć obie listwy i zmierz rozstaw: 510,1 mm.

**Dalej:** Odchyłka najwyżej 0,1 mm. Krok 3.


## ASA 1 i ASA 2

### ASA 1. Sanie, sprawdzenie skurczu

![](druk/rysunki/B1_1.png)


**Plik:** `ASA_1_Sanie_sprawdzenie_skurczu.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 3:52. **Filament:** 77 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `RL_sanie`, `RR_sanie`

**Sprawdź:** **Kalibracja skurczu.** Po ostygnięciu zmierz długość sań: model ma 92,8 mm. Skurcz w % = zmierzone / 92,8 × 100. Wpisz go w ustawieniach filamentu jako „Skurcz” i potnij resztę płyt od nowa.

**Dalej:** Sanie wchodzą we wspornik i nakrętka M5 w gniazdo. Krok 15.


### ASA 2. Silniki Z1 i Z3

![](druk/rysunki/B2_1.png)


**Plik:** `ASA_2_Silniki_Z1_i_Z3.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 17:15. **Filament:** 391 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `Z_silnik_lewy`, `Z_silnik_prawy`

**Sprawdź:** Silnik ma wejść w gniazdo, M5 przechodzi bez wiercenia.

**Dalej:** Krok 5.


## ASA 3 i ASA 4

### ASA 3. Silnik Z2, łożyska Z

![](druk/rysunki/B3_1.png)


**Plik:** `ASA_3_Silnik_Z2_lozyska_Z.3mf`

**Płyt w pliku:** 1. **Sztuk:** 4. **Czas:** 12:13. **Filament:** 272 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `Z_silnik_tyl`, `Z_lozysko_lewe`, `Z_lozysko_prawe`, `Z_lozysko_tyl`

**Sprawdź:** Łożysko 608 wciska się mocnym naciskiem dłoni.

**Dalej:** Kroki 5 i 10.


### ASA 4. Uchwyty gantry, po pomiarze belki

![](druk/rysunki/B4_1.png)


**Plik:** `ASA_4_Uchwyty_gantry_po_pomiarze_belki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 2. **Czas:** 6:10. **Filament:** 128 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 70%.

**Podpory:** niebieskie na rysunku.



**Części:** `uchwyt_gantry_lewy_v2`, `uchwyt_gantry_prawy_v2`

**Sprawdź:** **Tylko po pomiarze belki i próbie płyty PLA 7.** Zmierz widełki: 34,95 z lewej, 34,90 z prawej.

**Dalej:** Belka wchodzi z równym luzem. Krok 6.


## ASA 5 i ASA 6

### ASA 5. Przód XY lity: FR, T22, T23

![](druk/rysunki/B5_1.png)


**Plik:** `ASA_5_Przod_XY_lity_FR_T22_T23.3mf`

**Płyt w pliku:** 1. **Sztuk:** 3. **Czas:** 5:38. **Filament:** 144 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 100%.

**Podpory:** niebieskie na rysunku.



**Części:** `FR_mocowanie`, `t022_blok`, `t023_blok`

**Sprawdź:** Zmierz widełki T22 i T23: 17,3 mm.

**Dalej:** Stos z tulejami wchodzi bez rozpychania. Kroki 8 i 9.


### ASA 6. FL, krańcówki, narożniki stołu

![](druk/rysunki/B6_1.png)


**Plik:** `ASA_6_FL_krancowki_narozniki_stolu.3mf`

**Płyt w pliku:** 1. **Sztuk:** 6. **Czas:** 7:01. **Filament:** 150 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `FL_mocowanie`, `uchwyt_krancowek_XY`, `Z_naroznik_stolu` ×4

**Sprawdź:** Przymiarka jak płyty PLA 4 i 5.

**Dalej:** Kroki 7, 16 i 17.


## ASA 7 i ASA 8

### ASA 7. Ramiona Z i gniazda kul, lite

![](druk/rysunki/B7_1.png)
![](druk/rysunki/B7_2.png)


**Plik:** `ASA_7_Ramiona_Z_i_gniazda_kul_lite.3mf`

**Płyt w pliku:** 2. **Sztuk:** 6. **Czas:** 11:50. **Filament:** 354 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 100%.

**Podpory:** niebieskie na rysunku.



**Części:** `Z_ramie_lewe_400`, `Z_ramie_prawe_400`, `Z_ramie_tyl_400`, `Z_kula_lewa`, `Z_kula_prawa`, `Z_kula_tyl`

**Sprawdź:** Kołek Ø5 i kula Ø10 wchodzą w gniazda na lekki wcisk.

**Dalej:** Kroki 11 i 17.


### ASA 8. Nóżki

![](druk/rysunki/B8_1.png)


**Plik:** `ASA_8_Nozki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 8. **Czas:** 6:54. **Filament:** 141 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** brak.



**Części:** `nozka_gorna` ×4, `nozka_dolna` ×4

**Sprawdź:** Nakrętka M5 wchodzi w gniazdo.

**Dalej:** Krok 13.


## ASA 9 i ASA 10

### ASA 9. Tylne wsporniki RL i RR

![](druk/rysunki/B9_1.png)


**Plik:** `ASA_9_Tylne_wsporniki_RL_i_RR.3mf`

**Płyt w pliku:** 1. **Sztuk:** 4. **Czas:** 10:13. **Filament:** 212 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 60%.

**Podpory:** niebieskie na rysunku.



**Części:** `RL_wspornik_zewn`, `RL_wspornik_wewn`, `RR_wspornik_zewn`, `RR_wspornik_wewn`

**Sprawdź:** Przesuń sanie z płyty ASA 1 po wsporniku.

**Dalej:** Krok 14.


### ASA 10. Zacisk paska i podkładki

![](druk/rysunki/B10_1.png)


**Plik:** `ASA_10_Zacisk_paska_i_podkladki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 40. **Czas:** 1:26. **Filament:** 14 g.

**Ustawienia:** warstwa 0,12 mm, 4 obrysy, wypełnienie 100%.

**Podpory:** brak.



**Części:** `docisk_lewy`, `docisk_prawy`, `klin_paska` ×4, `zderzak_przod` ×2, `tulejka_stolu`, `plytka_ADXL`, `podkladka_M5_0_4` ×10, `podkladka_M5_0_6` ×10, `podkladka_M5_1_0` ×10

**Sprawdź:** Pasek w rowkach docisku. Podkładki zmierz i posortuj.

**Dalej:** Kroki 3, 18, 19 i 24.


## ASA 11 i ASA 12

### ASA 11. Kable

![](druk/rysunki/B11_1.png)


**Plik:** `ASA_11_Kable.3mf`

**Płyt w pliku:** 1. **Sztuk:** 33. **Czas:** 3:41. **Filament:** 87 g.

**Ustawienia:** warstwa 0,2 mm, 6 obrysów, wypełnienie 100%.

**Podpory:** niebieskie na rysunku.



**Części:** `prowadnica_wiazki_PTFE`, `stol_petla_staly`, `stol_petla_ruchomy`, `wiazka_glowica`, `kotwa_opaski` ×25, `oslona_rowka_200` ×4

**Sprawdź:** Prowadnica wchodzi na profil, a kotwica w rowek.

**Dalej:** Kroki 16, 21 i 23.


### ASA 12. Uchwyty zasilaczy

![](druk/rysunki/B12_1.png)
![](druk/rysunki/B12_2.png)


**Plik:** `ASA_12_Uchwyty_zasilaczy.3mf`

**Płyt w pliku:** 2. **Sztuk:** 6. **Czas:** 15:17. **Filament:** 341 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** niebieskie na rysunku.



**Części:** `zasilacz_wspornik_L` ×2, `zasilacz_wspornik_P` ×2, `zasilacz_dystans_20` ×2

**Sprawdź:** Przymierz do swoich zasilaczy. Ich wymiary to mój szacunek.

**Dalej:** Krok 22.


## ASA 13 i ASA 14

### ASA 13. Płyta wentylatorów, Pi, półka 5 V

![](druk/rysunki/B13_1.png)
![](druk/rysunki/B13_2.png)


**Plik:** `ASA_13_Plyta_wentylatorow_Pi_polka_5_V.3mf`

**Płyt w pliku:** 2. **Sztuk:** 3. **Czas:** 4:40. **Filament:** 114 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** brak.



**Części:** `wentylatory_4x4010`, `plytka_Raspberry_Pi4`, `zasilacz_5V_polka`

**Sprawdź:** Przymierz Raspberry Pi i wentylatory 4010.

**Dalej:** Kroki 22 i 23.


### ASA 14. Taca Octopus

![](druk/rysunki/B14_1.png)


**Plik:** `ASA_14_Taca_Octopus.3mf`

**Płyt w pliku:** 1. **Sztuk:** 1. **Czas:** 6:57. **Filament:** 169 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 40%.

**Podpory:** niebieskie na rysunku.



**Części:** `taca_Octopus_Max_EZ`

**Sprawdź:** Przymierz płytę Octopus.

**Dalej:** Krok 22.


## TPU 1

### TPU 1. Wkładki nóżek i zderzaki

![](druk/rysunki/C1_1.png)


**Plik:** `TPU_1_Wkladki_nozek_i_zderzaki.3mf`

**Płyt w pliku:** 1. **Sztuk:** 8. **Czas:** 2:18. **Filament:** 32 g.

**Ustawienia:** warstwa 0,2 mm, 4 obrysy, wypełnienie 100%.

**Podpory:** brak.



**Części:** `nozka_wkladka_TPU` ×4, `zderzak_tyl_TPU` ×4

**Sprawdź:** Wkładka ma się uginać pod palcem.

**Dalej:** Kroki 13 i 16.

