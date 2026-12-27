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
@@@
> **Druk mocowań jest wstrzymany.** Teraz drukuj tylko `druk/POMIARY/POMIARY_1`. Płyty PLA 2–12, ASA i TPU zmienią się po Twoich pomiarach.

**Kolejność**

1. `druk/POMIARY`: płyta 1, ok. 1 h 32 min, 43 g PLA. Płyta 2 to te same szablony co PLA 1.
2. Pomiar według `POMIARY_INSTRUKCJA.pdf`. Wyniki wpisujesz do `POMIARY_formularz.xlsx`.
3. Dopasowuję cały projekt i wymieniam pliki poniżej.
4. PLA 1–7: przymiarka mocowań, potem PLA 8–12, ASA i TPU.

Poniższa lista pokazuje obecną wersję. Czasy i masy będą się nieco różnić.

@LISTA@

Czas i masa pochodzą z cięcia w Bambu Studio.

| Materiał | Sztuk | Czas | Zużycie | Kup |
|---|---|---|---|---|
@SUMY@
