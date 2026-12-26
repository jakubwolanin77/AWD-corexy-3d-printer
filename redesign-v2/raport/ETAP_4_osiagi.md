# Etap 4: prędkości i osiągi

> **Aktualizacja:** śruby 400 mm, nowe limity przyspieszeń i naciąg są w `ETAP_7_400mm_i_szybkosc.md`. Wartości poniżej zostają do porównania.

> **Uwaga:** etap 6 poprawił część tych danych. Obowiązuje `ETAP_6_double_check.md`.

![Osiągi](osiagi.png)

## Wynik
**Silniki nie są ograniczeniem.** Ograniczają drgania w osi Y i przepływ hotendu.

| Ustawienie | Start | Po input shaperze |
|---|---|---|
| `max_velocity` | 300 mm/s | 500 mm/s |
| `max_accel` | 3000 mm/s² | 5000–6000 mm/s², zależnie od zmierzonego Y |
| Ściana zewnętrzna | 100–150 mm/s, 2000–3000 mm/s² | według wydruku próbnego |
| `square_corner_velocity` | 5 mm/s | 8 mm/s, jak dotąd |

Dotychczasowe `max_accel: 15000` jest za duże dla osi Y. Sam pomiar z pracy dawał tam 6700 mm/s².

## Dane
| Wielkość | Wartość | Skąd |
|---|---|---|
| Silnik | 0,59 Nm, 2 A, 3 mH, 1,6 Ω | praca |
| Prąd roboczy | 1,1 A skutecznie | makro w printer.cfg |
| Koło | 20 zębów, promień 6,37 mm | praca |
| Masa w X | 0,45 kg | praca |
| Masa w Y | 2,0–2,5 kg w pracy; 1,2–1,5 kg z mojego zliczenia części | patrz niżej |

Masa z modelu: ASA 1,07 g/cm³, karbon 1,6 g/cm³. Szyny, wózki i rolki wziąłem z typowych danych, więc to szacunek.

## Obliczone
| Prędkość | Moment przy 48 V | Siła 4 silników |
|---|---|---|
| do 900 mm/s | 0,325 Nm | 204 N |
| 1000 mm/s | 0,318 Nm | 200 N |
| 1500 mm/s | 0,246 Nm | 155 N |

- To górna granica z modelu silnika, bez tarcia i rezonansów. Z zapasem 50% wychodzi ok. 40 m/s² przy 2,5 kg. Praca podaje 44 m/s².
- Do 5000 mm/s² przy 2,5 kg potrzeba tylko 12,5 N.
- Przy 24 V moment zaczyna spadać już ok. 450 mm/s.

## Paski i rezonans
| Wielkość | Wartość |
|---|---|
| Sztywność napędu w środku pola | ok. 98 N/mm |
| Rezonans X | 74 Hz w środku (z kalibracji), 83–88 Hz przy narożach |
| Rezonans Y, środek pola | 41–50 Hz dla masy 1,5–1,0 kg |
| Rezonans Y, naroża | 45–59 Hz |

- Sztywność paska dobrałem tak, żeby X zgadzał się z Twoim pomiarem 74 Hz. Nie jest to dana z katalogu.
- Przy tej samej sztywności pomiar Y 50–55 Hz pasuje do masy 0,8–1,0 kg, a nie 2–2,5 kg. Zważ kompletne gantry.
- Silniki stoją prawie tam, gdzie dotąd, więc nowe mocowania same nie podniosą wyraźnie częstotliwości. Poprawa może przyjść ze sztywniejszych mocowań i lżejszego gantry.
- Klipper pozwala na przyspieszenie proporcjonalne do kwadratu częstotliwości. Dla Y 50 Hz i filtru MZV wychodzi ok. 7400 mm/s², dla 46 Hz ok. 6200.

## Przepływ hotendu
Dragon HF: 30–35 mm³/s według pracy. Dla ASA zacznij od 25 mm³/s.

| Ścieżka | 25 mm³/s | 30 mm³/s | 35 mm³/s |
|---|---|---|---|
| 0,42×0,20 mm | 298 mm/s | 357 mm/s | 417 mm/s |
| 0,45×0,25 mm | 222 mm/s | 267 mm/s | 311 mm/s |
| 0,50×0,30 mm | 167 mm/s | 200 mm/s | 233 mm/s |

Prędkość 500 mm/s przyda się więc tylko do przejazdów. Przy 5000 mm/s² rozpędzenie do 300 mm/s zajmuje 9 mm, a do 500 mm/s 25 mm.
