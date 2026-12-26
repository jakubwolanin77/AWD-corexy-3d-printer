# Etap 5: sztywność ramy i mocowań

> **Uwaga:** etap 6 poprawił część tych danych. Obowiązuje `ETAP_6_double_check.md`.

## Wynik
- **Rama buja się w bok z częstotliwością ok. 16–24 Hz.** Obniżenie profili Y niczego nie pogarsza (+0,1 do +0,7 Hz).
- **Najskuteczniejsze usztywnienie:** skośne płaskowniki na lewym i prawym boku. Y rośnie z ok. 20 do 50 Hz.
- **Nowe mocowania są co najmniej 12 razy sztywniejsze niż sam pasek.** Najbardziej ugina się `t023_blok`, 0,17 mm.

## Rama
![Drgania ramy](rama_drgania.png)

Model belkowy z profili 2020 (E 69 GPa, I 6531 mm⁴, 0,429 kg/m), stopy utwierdzone. Ten sam model policzyłem w CalculiX.

**Porównanie z pracą:** sztywne węzły, 2 kg na gantry.

| | X | Y |
|---|---|---|
| Praca, MES | 35,6 Hz | 33,4 Hz |
| Mój model | 30,1 Hz | 29,2 Hz |
| CalculiX, dwie najniższe postacie | 32,0 i 30,4 Hz | |

**Pełne masy:** silniki 0,38 kg z mocowaniami, stół 4,2 kg, gantry 1,5 kg (szacunki).

| Połączenia | Profile po staremu X / Y | Obniżone o 18,5 mm X / Y |
|---|---|---|
| idealnie sztywne | 24,0 / 22,6 Hz | 24,1 / 23,3 Hz |
| średnie, 2 kNm/rad | 20,7 / 19,2 Hz | 20,9 / 19,6 Hz |
| podatne, 0,5 kNm/rad | 17,7 / 16,0 Hz | 17,9 / 16,3 Hz |

Sztywność kątowników przyjąłem jako zakres, bo nie znam ich danych. Na miękkich nogach (100 N/mm na nogę) wychodzi ok. 10 Hz.

**Dlaczego pomiar dał 74 i 50–55 Hz:** ADXL na głowicy pokazuje głównie rezonans paska z masą głowicy i gantry, a mój model ramy pasków nie zawiera. To dwa różne zjawiska. Kołysanie ramy możesz sprawdzić, mocując ADXL do górnego profilu.

## Usztywnienia ramy
Płaskownik stalowy 20×3 mm na krzyż, przykręcony w narożach.

| Wariant | X | Y |
|---|---|---|
| bez usztywnień | 21 Hz | 20 Hz |
| **lewy i prawy bok** | 21 Hz | **50 Hz** |
| tył | 22 Hz | 19 Hz |
| boki i tył | 24 Hz | 50 Hz |
| boki, tył i góra | 40 Hz | 50 Hz |
| same płytki w narożach (10 kNm/rad) | 23 Hz | 22 Hz |

Przyjąłem połowę sztywności samego płaskownika, bo śruby też się poddają. Nie sprawdzałem płaskowników w złożeniu, więc przed wierceniem przymierz je do mocowań silników Z i XY.

Zacznij od boków. Góra ogranicza dostęp, więc dodaj ją tylko wtedy, gdy oś X nadal faluje. Sztywna płyta przykręcona na całym obwodzie zadziała podobnie.

## Mocowania z ASA pod naciągiem paska
CalculiX, elementy C3D10, 40 N na każdy odcinek paska. Ugięcie liczone na środku koła lub rolki.

| Część | E 1,5 GPa | E 2,0 GPa | E 2,5 GPa | Sztywność |
|---|---|---|---|---|
| FL | 0,020 mm | 0,015 mm | 0,012 mm | 3700 N/mm |
| RL, RR z saniami | 0,030 mm | 0,023 mm | 0,018 mm | 3500 N/mm |
| FR | 0,096 mm | 0,072 mm | 0,058 mm | 790 N/mm |
| t022 | 0,196 mm | 0,147 mm | 0,118 mm | 380 N/mm |
| **t023** | 0,225 mm | **0,169 mm** | 0,135 mm | 335 N/mm |

- Jeden odcinek paska ma ok. 27 N/mm, więc to on decyduje o sztywności napędu.
- Naprężenia poza pojedynczymi punktami nie przekraczają 4,3 MPa. Typowa wytrzymałość ASA to ok. 40 MPa, ale pod stałym obciążeniem i w cieple materiał pełznie.
- `t022`, `t023` i `FR` drukuj z wypełnieniem 100%. Po pierwszej dobie sprawdź napięcie pasków.

## Czego ten model nie obejmuje
- Styk z profilem jest idealnie sklejony, a sanie są zespolone ze wspornikami. W rzeczywistości ugięcia będą większe.
- Śruby osi rolek, które usztywniają widełki t022 i t023, są pominięte. To działa w drugą stronę.
- Nie ma słabszego połączenia między warstwami, pełzania ani temperatury.
