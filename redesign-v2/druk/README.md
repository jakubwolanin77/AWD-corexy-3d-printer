# Pliki do druku: Bambu Lab P2S, dysza 0,4 mm

Pocięte w Bambu Studio 2.9 profilem producenta dla P2S. Czas i masa pochodzą z wyniku cięcia. **Nic nie było jeszcze drukowane.**

## Prototypy PLA: drukuj po kolei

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

**Nr 7 drukuj dopiero po zmierzeniu belki szablonem z nr 1.** Jeśli otwory wypadają inaczej niż 7,05 i 20,05 mm z lewej oraz 7,35 i 20,35 mm z prawej, podaj mi odczyt i poprawię uchwyty.

## Jak wydrukować
1. Otwórz w Bambu Studio plik **`.3mf` bez „gcode” w nazwie** (Plik → Otwórz projekt). Ma już ułożone części i ustawienia.
2. Sprawdź trzy rzeczy:
   - drukarka: Bambu Lab P2S, dysza 0,4 mm;
   - płyta: **Textured PEI**. Jeśli masz inną, zmień ją na liście;
   - filament: w projekcie jest `Generic PLA`. Przypisz go do swojej szpuli w AMS, a dla PLA Bambu wybierz jej profil.
3. Kliknij „Potnij płytę” i obejrzyj pierwszą warstwę oraz podpory.
4. Drukuj.

Plik `.gcode.3mf` to ta sama płyta już pocięta, do podglądu. Do druku lepszy jest projekt, bo Studio dopasuje go do Twojej szpuli i AMS.

## Profile
Leżą w `profile/`. Projekty mają je w sobie, więc import jest potrzebny tylko do własnych części: Plik → Importuj → Importuj konfiguracje.

| Profil | Na bazie | Co zmieniłem |
|---|---|---|
| `AWD PLA prototyp` | 0.20mm Standard @BBL P2S | 3 obrysy, wypełnienie 15%, gyroid |
| `AWD PLA przyrzady` | 0.20mm Standard @BBL P2S | 4 obrysy, 7 warstw góra i dół, 40%, gyroid |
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
