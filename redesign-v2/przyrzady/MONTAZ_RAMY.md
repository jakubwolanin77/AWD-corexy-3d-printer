# Skręcenie ramy na nowo – kolejność (wersja 2)

> **Etap 12:** pełna kolejność z rysunkami jest w `INSTRUKCJA_MONTAZU.pdf`. Gdy coś się różni, obowiązuje instrukcja. Kątowniki, których się nie zakłada, są tam na stronie 3.
>
> **Etap 13:** doszły cztery przymiary: `wzorzec_slupka_205.2`, `wzorzec_konca_szyny_Y_31.5`, `przymiar_kola_22.5` i `wzorzec_kuli_123.0`. Tabela wszystkich: instrukcja, „Przyrządy i wymiary, które ustawiają”.

## Zanim zaczniesz
- **Sprawdź przyrządy.** Drukuje je krzywa drukarka, więc przenoszą jej błąd kąta i skali.
  - Kąty narożnika sprawdź kątownikiem stalowym. Dopuść najwyżej 0,1 mm szczeliny na 100 mm.
  - Wysokość wzorców zmierz suwmiarką: 118,50 i 100,00 mm. Brak uzupełnij folią albo popraw `SHRINK` w `jigs.py`.
- Pracuj na płaskim blacie (szyba, płyta kamienna).
- Sprawdź, czy słupki mają jednakową długość (620), a poziome jednakową (490). Różnicy ponad 0,2 mm nie da się wyprostować skręcaniem.

## Kolejność
1. **Dolny pierścień.** Połącz profile z 4 słupkami. Załóż narożniki `narozny_3x90` od zewnątrz, dociśnij i skręć śrubami M5 z nakrętkami T. Kątowniki ramy dokręć tylko lekko.
2. **Przekątne dolne.** Zmierz obie po zewnętrznych narożach: **749,5 mm**. Różnica między nimi najwyżej 0,5 mm. Liczy się różnica, nie sama wartość. Popraw ściskiem po dłuższej przekątnej i dokręć.
3. **Górny pierścień.** Przełóż narożniki na górę i powtórz pomiar 749,5 mm.
4. **Przekątne czterech boków** po zewnętrznych narożach: **815,7 mm**, różnica najwyżej 0,5 mm. Dopiero teraz dokręć wszystkie kątowniki do końca, na krzyż.
5. **Środkowy profil przedni i tylny.** Wstaw `wysokosc_X_100.00` między górny a środkowy profil przy obu słupkach, dociśnij profil do wzorca i dokręć. Góra profilu wypada 500 mm od dołu ramy.
6. **Środkowy profil lewy i prawy.** Tak samo z `wysokosc_Y_118.50`. Góra profilu wypada 481,5 mm od dołu ramy, czyli 18,5 mm niżej niż dotąd.
   **Środkowy słupek tylny.** Wstaw `wzorzec_slupka_205.2` między lewy tylny słupek a środkowy, na dole i na górze. Koniec wzorca wyreguluj śrubą M5x16 na 205,2 mm.
7. **Pierwsza szyna Y (lewa).** Połóż ją na górze profilu. Koniec szyny ustaw klockiem `wzorzec_konca_szyny_Y_31.5` od tylnego słupka. Załóż 2 siodła `siodlo_szyny` i dokręcaj M3 od środka na zewnątrz, przesuwając siodła.
8. **Druga szyna Y (prawa).** Wycentruj ją siodłem i lekko przykręć.
9. **Równoległość.** Skręć obie listwy `rozstaw_szyn` śrubami M5 na lewej i prawej szynie z przodu (nominalnie 510,1 mm między osiami). Zablokuj, przenieś na środek i na tył. Ma wchodzić bez siły. Popraw prawą szynę i dokręć.
10. **Skręcenie płaszczyzn.** Przyłóż prostą listwę w poprzek obu szyn z przodu i z tyłu. Popatrz wzdłuż, czy listwy są równoległe. Gantry ma przesuwać się ręką jednakowo lekko na całej długości.
11. **Szyny Z:** ustaw na klocku `wzorzec_szyn_Z_400`, przód 39,5 mm nad dolnym profilem, tył 63 mm nad blatem. Opis: `INSTRUKCJA_MONTAZU.pdf`, krok 4.
12. Zdejmij przyrządy i przejdź do montażu XY.

## Montaż XY z regulacją
Profil Y jest bazą. Części dociskaj najpierw do niego. Jeśli przy słupku albo pod stopką FL zostaje szpara, wsuń tam podkładki. Nie dociągaj części śrubą na siłę.

1. **Koła na silnikach.** Koło nakładaj **piastą do silnika**. Środek paska ma być 16,0 mm od czoła silnika, czyli dalsza krawędź koła 22,5 mm od czoła. Ustaw to `przymiar_kola_22.5`. Dokręć wkręty przed włożeniem silnika, bo piasta chowa się w otworze płyty.
2. **Lewy uchwyt gantry v2.** Przykręć go lekko do wózka czterema M3x16 (fasolki ±1,5 mm w X). Prawy uchwyt v2 przykręć do wózka na sztywno. Przełóż rolki, wsuń belkę i ustaw ją równo między ściankami gniazd. Przesuń gantry kilka razy na całej długości i dopiero wtedy dokręć lewy uchwyt.
3. **Rolki t022 i t023.** Widełki mają 17,3 mm. Od dołu: podkładka 1, tuleja 1,6, rolka 12, tuleja 1,6, podkładka 1. Oś dokręć tylko 0,5 Nm. Pasek ma być na wysokości kół (±0,3 mm). t023 ma też regulację ±2 mm w X.
4. **Przód, w tej kolejności:**
   1. FL z silnikiem i kołem: przyłóż z lewej, 33 mm za miejscem docelowym, przesuń do przodu. Pod stopkę daj 1 mm podkładek.
   2. t022 z rolką i osią: wsuń od środka.
   3. FR bez silnika: wsuń z prawej 30 mm wyżej i opuść.
   4. t023 z rolką i osią: wsuń od środka. Szparę przy słupku koniecznie wypełnij podkładkami.
   5. Silnik FR z kołem: wsuń od środka, M3 dokręć od dołu.

   Fasolki pozwalają na ±2 mm.
5. **Tył z saniami.** Silniki mają ±2 mm w X. Ustaw je tak, żeby odcinki paska między kołem a gantry były równoległe do szyny: odległość paska od szyny z przodu i z tyłu ma się różnić najwyżej o 0,3 mm.
6. Przed włączeniem przesuń gantry ręką do obu końców i sprawdź, czy pasek nigdzie nie ociera.

Długości śrub i liczba podkładek: `raport/ETAP_6_double_check.md`, rozdział 5.

## Napinanie paska
Poluzuj 4 śruby M5 blokady, od góry sań. Dokręcaj obie śruby napinające po równo, aż **przedni odcinek poprzeczny** (507 i 512 mm) osiągnie **50 Hz**, czyli 26–39 N (zależnie od masy paska), a obie pętle będą takie same. Praca podaje 45–55 Hz, ale dla odcinka 460 mm. Szczegóły: `raport/ETAP_3_instrukcje.md`. Zablokuj 4 śruby M5. Do 55 Hz idź tylko wtedy, gdy pomiar input shapera wyraźnie się poprawia. Powyżej 55 Hz nie napinaj. Uzasadnienie: `raport/ETAP_7_400mm_i_szybkosc.md`. Po dobie i po pierwszym nagrzaniu komory dociągnij śruby.
