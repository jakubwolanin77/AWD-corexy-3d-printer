# Etap 11: nóżki antywibracyjne

> **Etap 12:** nóżka ma teraz śrubę M5x45 zamiast pręta M8, a górę trzymają 4 × M5x16. Aktualny montaż: `INSTRUKCJA_MONTAZU.pdf`, krok 13. Obliczenia: `ETAP_12_final.md`.

**Zalecam sztywne nóżki z ASA, śrubę M8 do poziomowania i cienką wkładkę: guma 3 mm albo pełne TPU 5 mm.** Miękkie nóżki, np. piłki squash, rozbujałyby drukarkę.

## 1. Dlaczego nie miękkie
Masa drukarki to ok. 18 kg [S]: rama 3,8, silniki, stół, elektronika i zasilacze ok. 12, wydruki ok. 2. Na nóżkę wypada ok. 4,5 kg. Częstotliwości policzyłem modelem ramy z etapu 5.

| Nóżka | X / Y bez usztywnień | Y z płaskownikami | Pionowo | Ocena |
|---|---|---|---|---|
| przykręcona na sztywno | 21 / 19 Hz | ok. 38 Hz | – | tylko teoria |
| **ASA i guma 3 mm** | 14 / 12 Hz | **35 Hz** | powyżej 300 Hz | **zalecane** |
| ASA i pełne TPU 95A | 15 / 12 Hz | ok. 35 Hz | ok. 300 Hz | równorzędne |
| TPU, wypełnienie 40% | 14 / 12 Hz | 28 Hz | 80 Hz | kompromis dla ciszy |
| odbojnik gumowy M8, 30×20 | 12 / 10 Hz | 16 Hz | 40 Hz | nie |
| TPU, wypełnienie 15% | 11 / 10 Hz | ok. 15 Hz | 35 Hz | nie |
| piłki squash | 2 / 2 Hz | ok. 2 Hz | 5 Hz | nie, stół ugina się o ok. 12 mm |

Sztywności gumy, TPU i piłek to szacunki [S].

- Ruchy wypełnienia pobudzają maszynę mniej więcej przy 20–60 Hz, a rezonanse gantry leżą przy 50–140 Hz. Miękkie nóżki tłumią hałas przenoszony na biurko, ale przy każdym zwrocie cała drukarka płynie.
- Twarda wkładka nie izoluje całkowicie. Tłumi stukanie i wysokie tony, a drukarka się nie ślizga.
- **Więcej niż nóżki dają płaskowniki na bokach:** z 12 do 35 Hz.
- **Input shaper zmierz dopiero na docelowych nóżkach i w docelowym miejscu.**

## 2. Cicho i sztywno: ciężka płyta
Najlepszy kompromis: te same nóżki na płycie chodnikowej, a pod płytą pianka 10–20 mm. Płyta dokłada masę, więc buja się dużo wolniej i mniej. Nóżki stoją co 51 cm, więc płyta musi mieć min. **60 × 60 cm**. Przy 5 cm grubości waży ok. 40 kg, sprawdź nośność biurka.

## 3. Budowa
| Część | Szt. | Druk |
|---|---|---|
| `nozka_gorna` | 4 | ASA, 5 ścianek |
| `nozka_dolna` | 4 | ASA, 5 ścianek |
| `nozka_wkladka_TPU` | 4 | TPU 95A, **100% wypełnienia** |
| Pręt M8, ok. 50 mm | 4 | z Aneta albo kupny |
| Nakrętka M8 | 16 | 4 na nóżkę |
| M5x14, podkładka, nakrętka T | 16 | 4 na nóżkę |

- Zamiast TPU wytnij krążek Ø40 z gumy 3–5 mm.
- Prześwit pod ramą: ok. 56–70 mm, regulacja ok. 15 mm. Elektronika jest z tyłu, więc spód zostaje wolny, a powietrze ma dojście.
- Gwint w czole słupka nie jest potrzebny. Nóżka trzyma się dwóch dolnych belek, a słupek opiera się wprost na niej.

## 4. Montaż
1. Połóż drukarkę na boku, najlepiej przed założeniem stołu.
2. Przykręć `nozka_gorna` w każdym narożniku: po dwie M5x14 w każdą belkę.
3. Wciśnij nakrętkę M8 od spodu w `nozka_gorna` i drugą od spodu w `nozka_dolna`.
4. Wkręć pręt w dolną stopę, zablokuj nakrętką od góry. Pręt nie może wystawać z dołu.
5. Nakręć nakrętkę kontrującą, wkręć pręt w górną część. Wklej wkładkę.
6. Wypoziomuj trzema nóżkami, czwartą doprowadź do styku. Dokręć kontry **do góry**.
7. Ramę ustawiaj przyrządami na płaskim blacie **przed** założeniem nóżek.

## 5. Stateczność i wytrzymałość
- Środek ciężkości jest ok. 0,3 m nad ziemią, a do krawędzi podparcia ma ok. 0,25 m. Drukarka zaczęłaby się przewracać przy ok. 8 m/s² całej maszyny. Brama 1,05 kg przy 24 000 mm/s² daje 25 N, czyli ok. 1,4 m/s².
- Nacisk na wkładkę to ok. 0,04 MPa, bardzo mało dla gumy, TPU i ASA.
- Kontrola modelu: szczelne siatki, 0 kolizji z ramą i osią Z.
