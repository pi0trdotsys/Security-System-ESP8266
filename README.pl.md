<div align="center">

<img src="Security_System_App/app/src/main/ic_launcher-playstore.png" width="96" alt="">

# Security System ESP8266

**Domowy alarm, który wykrywa ruch, hałas, wyciek wody, złe powietrze i otwarte drzwi, zbudowany z ESP8266 i tanich czujników.**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![CI](https://github.com/pi0trdotsys/Security-System-ESP8266/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/Security-System-ESP8266/actions/workflows/ci.yml)
![ESP8266](https://img.shields.io/badge/ESP8266-Arduino-E7352C?logo=espressif&logoColor=white)
![Android 7+](https://img.shields.io/badge/Android-7%2B-3DDC84?logo=android&logoColor=white)
[![Licencja](https://img.shields.io/github/license/pi0trdotsys/Security-System-ESP8266)](LICENSE)

[Zgłoś problem](https://github.com/pi0trdotsys/Security-System-ESP8266/issues)

</div>

Projekt ma trzy części: szkice na ESP8266, które odczytują czujniki i włączają alarm na miejscu, API we Flasku, które zapisuje odczyty w bazie MySQL, oraz aplikację na Androida, zaprojektowaną tak, żeby pokazywać stan domu na jednym ekranie. To moja praca dyplomowa ze studiów pierwszego stopnia na Politechnice Wrocławskiej, oceniona na 5 (bardzo dobry).

W repozytorium są elementy, z których składa się system, a nie gotowa instalacja. Czego brakuje, opisuje [Status projektu](#status-projektu).

## Zrzuty ekranu

| Wszystko w porządku | Alarm: ruch | Brak połączenia |
|:---:|:---:|:---:|
| <img src="img/1.jpg" width="220" alt="Aplikacja ze statusem OK i zielonymi znacznikami na kafelkach włamania, hałasu, ognia i CO2 oraz wycieku wody"> | <img src="img/2.jpg" width="220" alt="Aplikacja ze statusem Alarm i czerwonym wykrzyknikiem na kafelku włamania"> | <img src="img/3.jpg" width="220" alt="Aplikacja ze statusem Unknown i komunikatem, że telefon nie ma połączenia"> |

## Funkcje

- **Sześć rodzajów zdarzeń:** ruch, hałas, wyciek wody, ogień i CO<sub>2</sub> (jeden czujnik jakości powietrza) oraz otwarcie drzwi lub okna.
- **Alarm na miejscu:** każdy szkic włącza diodę i brzęczyk, więc alarm działa bez sieci i bez telefonu.
- **Jeden szkic na czujnik:** każdy czujnik zbudujesz i sprawdzisz osobno, w dowolnej kolejności.
- **API do odczytów:** Flask z osobnymi adresami dla każdego czujnika, żeby dodawać, odczytywać, zmieniać i usuwać wartości.
- **Wszystko na jednym ekranie:** aplikacja na Androida ma jeden wspólny status oraz kafelki włamania, hałasu, ognia i CO<sub>2</sub> oraz wycieku wody.
- **Po polsku i po angielsku:** aplikacja na Androida ma język telefonu.
- **Dokumentacja na miejscu:** noty katalogowe, wyprowadzenia czujników i tabele wpływu CO<sub>2</sub> na człowieka.

## Jak zacząć

```bash
git clone https://github.com/pi0trdotsys/Security-System-ESP8266.git
cd Security-System-ESP8266
```

### Czujniki

Otwórz w Arduino IDE szkic do swojego czujnika, na przykład `PIR/PIR.ino`, wybierz swoją płytkę ESP8266 i wgraj program. Piny są w części [Sprzęt](#sprzęt). Monitor portu szeregowego (9600 bodów) pokazuje po polsku stan czujnika.

### API

1. Utwórz bazę MySQL z pięcioma tabelami, po jednej na czujnik:

   ```sql
   CREATE TABLE gas_values        (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   CREATE TABLE motion_values     (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   CREATE TABLE reedswitch_values (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   CREATE TABLE sound_values      (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   CREATE TABLE water_values      (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   ```

2. W pliku `Security_System_API/app.py`, w funkcji `db_connection()`, zastąp gwiazdki danymi swojej bazy (w polu `charset` wpisz `utf8mb4`). Nie publikuj ich.
3. Zainstaluj biblioteki i uruchom serwer:

   ```bash
   python3 -m pip install flask pymysql
   python3 Security_System_API/app.py
   ```

4. Dodaj odczyt i sprawdź, czy się zapisał:

   ```bash
   curl -d value=420 http://127.0.0.1:5000/gas
   curl http://127.0.0.1:5000/gas
   ```

### Aplikacja na Androida

Otwórz folder `Security_System_App/` w Android Studio albo zbuduj aplikację z wiersza poleceń (potrzebne są JDK 17 i Android SDK):

```bash
cd Security_System_App
./gradlew assembleDebug
```

## Sprzęt

W każdym szkicu brzęczyk jest na pinie D5, a dioda na pinie D8.

| | Część | Szkic | Pin czujnika | Alarm, gdy |
|:---:|---|---|---|---|
| <img src="img/pir.jpg" width="90" alt="Czujnik ruchu PIR z białą kopułką"> | Czujnik ruchu (PIR) **HC-SR505**, kąt widzenia 100°, zasięg do 3 m. Na zdjęciu większy HC-SR501. | `PIR/` | D1 | wykryto ruch |
| <img src="img/sound.jpg" width="90" alt="Czerwony moduł czujnika dźwięku z mikrofonem"> | **Czujnik dźwięku** z mikrofonem pojemnościowym | `Sound_Sensor/` | D1 | jest hałas |
| <img src="img/water_sensor.png" width="90" alt="Czerwony czujnik poziomu cieczy z równoległymi ścieżkami"> | Analogowy czujnik poziomu cieczy **SE045** | `Water_Sensor/` | A0, zasilanie z D1 | odczyt przekracza 400 |
| <img src="img/MQ-135.png" width="90" alt="Czujnik gazu MQ-135 na niebieskiej płytce"> | Czujnik jakości powietrza **MQ-135** (benzen, amoniak, CO<sub>2</sub>) | `Gas_Sensor/` | A0 | odczyt przekracza 1000 |
| <img src="img/magnetic.jpg" width="90" alt="Biały kontaktron z przewodem"> | Kontaktron **MC-38** do drzwi lub okna | `Reed_Switch/` | D1 | drzwi lub okno się otworzą |
| <img src="img/esp8266.jpg" width="90" alt="Płytka ESP8266 ze złączem USB"> | Płytka **ESP8266** z Wi-Fi | wszystkie | | |

Wyprowadzenia obu czujników PIR są w `Pin_out/`, a noty katalogowe w `Datasheet/`.

## Opis API

W tabeli przykładem jest `gas`. Takie same adresy mają `motion`, `reedswitch`, `sound` i `water`.

| Zapytanie | Co robi |
|---|---|
| `GET /gas` | zwraca wszystkie odczyty jako JSON |
| `POST /gas` | dodaje odczyt z pola formularza `value` |
| `GET /specgas/<id>` | zwraca jeden odczyt |
| `PUT /specgas/<id>` | zmienia odczyt, nowa wartość w polu formularza `value` |
| `DELETE /specgas/<id>` | usuwa odczyt |

Na potrzeby pracy dyplomowej API działało na Heroku.

## Prywatność

Odczyty trafiają tylko do Twojej bazy MySQL. API nie ma logowania, więc każdy, kto dotrze do jego adresu, może czytać, zmieniać i usuwać odczyty. Trzymaj je w sieci domowej albo zabezpiecz dostęp po swojemu. Aplikacja sprawdza tylko, czy telefon jest online, i niczego nie wysyła.

## Technologie

- ESP8266 i szkice Arduino (C++)
- Python, Flask, PyMySQL i MySQL
- aplikacja na Androida w Javie: AppCompat, Material Components, ConstraintLayout, Gradle (Kotlin DSL)

## Dla deweloperów

API ma testy, które nie potrzebują bazy ani sieci. GitHub Actions uruchamia je przy każdym pull requeście.

```bash
python3 -m pip install flask pymysql pytest
python3 -m pytest -q
```

| Ścieżka | Co zawiera |
|---|---|
| `PIR/`, `Sound_Sensor/`, `Water_Sensor/`, `Gas_Sensor/`, `Reed_Switch/` | szkice na ESP8266 |
| `Security_System_API/` | API we Flasku (`app.py`) i niedokończony skrypt do tworzenia tabel (`db.py`), który jeszcze nie działa |
| `Security_System_App/` | aplikacja na Androida |
| `tests/` | testy API |
| `Datasheet/`, `Pin_out/`, `Sensor_Analysis/` | noty katalogowe, wyprowadzenia, tabele CO<sub>2</sub> |

## Status projektu

Ukończony projekt studencki, zmienia się rzadko. To nie jest certyfikowany alarm, więc nie zastępuj nim czujnika dymu ani gazu. Znane ograniczenia kodu w tym repozytorium:

- Szkice nie łączą się z Wi-Fi i nie wysyłają odczytów do API.
- Aplikacja pokazuje sam wygląd ekranu: nie pobiera danych, więc status pozostaje „Unknown”.
- Szkic czujnika gazu porównuje surowy odczyt (od 0 do 1023) z progami podanymi w ppm, więc wymaga kalibracji.

## Licencja

MIT, zobacz [LICENSE](LICENSE). Noty katalogowe i zdjęcia części należą do ich właścicieli.
