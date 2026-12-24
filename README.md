<div align="center">

<img src="Security_System_App/app/src/main/ic_launcher-playstore.png" width="96" alt="">

# Security System ESP8266

**A home alarm for motion, noise, water leaks, air quality and open doors, built from an ESP8266 and inexpensive sensors.**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![CI](https://github.com/pi0trdotsys/Security-System-ESP8266/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/Security-System-ESP8266/actions/workflows/ci.yml)
![ESP8266](https://img.shields.io/badge/ESP8266-Arduino-E7352C?logo=espressif&logoColor=white)
![Android 7+](https://img.shields.io/badge/Android-7%2B-3DDC84?logo=android&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/Security-System-ESP8266)](LICENSE)

[Report a problem](https://github.com/pi0trdotsys/Security-System-ESP8266/issues)

</div>

The project has three parts: ESP8266 sketches that read the sensors and raise a local alarm, a Flask API that stores readings in a MySQL database, and an Android app designed to show the state of the home on one screen. It was my bachelor's thesis at Wrocław University of Science and Technology and received a grade of 5 (A, excellent).

This repository holds the building blocks of the system rather than a ready-made installation. What is missing is listed in [Project status](#project-status).

## Screenshots

| Everything is fine | Motion alarm | No connection |
|:---:|:---:|:---:|
| <img src="img/1.jpg" width="220" alt="App with the status OK and green check marks on the tiles for burglary, noise, fire and CO2, and water leak"> | <img src="img/2.jpg" width="220" alt="App with the status Alarm and a red exclamation mark on the burglary tile"> | <img src="img/3.jpg" width="220" alt="App with the status Unknown and the message that the phone has no connection"> |

## Features

- **Six kinds of events:** motion, noise, water leak, fire and CO<sub>2</sub> (one air quality sensor), and an opened door or window.
- **Alarm on the spot:** every sketch turns on an LED and a buzzer, so the alarm works without a network or a phone.
- **One sketch per sensor:** build and test each sensor separately, in any order.
- **API for readings:** Flask with separate addresses for each sensor to add, read, change and delete values.
- **Everything on one screen:** the Android app has one overall status and tiles for burglary, noise, fire and CO<sub>2</sub>, and water leak.
- **English and Polish:** the Android app follows the language of your phone.
- **Documentation included:** datasheets, sensor pinouts and tables showing how CO<sub>2</sub> affects people.

## Getting started

```bash
git clone https://github.com/pi0trdotsys/Security-System-ESP8266.git
cd Security-System-ESP8266
```

### Sensors

Open the sketch for your sensor in the Arduino IDE, for example `PIR/PIR.ino`, choose your ESP8266 board and upload it. The pins are in the [Hardware](#hardware) section. The serial monitor (9600 baud) shows the state of the sensor, in Polish.

### API

1. Create a MySQL database with five tables, one for each sensor:

   ```sql
   CREATE TABLE gas_values        (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   CREATE TABLE motion_values     (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   CREATE TABLE reedswitch_values (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   CREATE TABLE sound_values      (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   CREATE TABLE water_values      (id INTEGER PRIMARY KEY NOT NULL AUTO_INCREMENT, value INTEGER NOT NULL);
   ```

2. In `Security_System_API/app.py`, in the `db_connection()` function, replace the asterisks with the details of your database (for `charset`, enter `utf8mb4`). Do not publish them.
3. Install the libraries and start the server:

   ```bash
   python3 -m pip install flask pymysql
   python3 Security_System_API/app.py
   ```

4. Add a reading and check that it is there:

   ```bash
   curl -d value=420 http://127.0.0.1:5000/gas
   curl http://127.0.0.1:5000/gas
   ```

### Android app

Open the `Security_System_App/` folder in Android Studio, or build the app from the command line (you need JDK 17 and the Android SDK):

```bash
cd Security_System_App
./gradlew assembleDebug
```

## Hardware

In every sketch the buzzer is on pin D5 and the LED on pin D8.

| | Part | Sketch | Sensor pin | Alarm when |
|:---:|---|---|---|---|
| <img src="img/pir.jpg" width="90" alt="PIR motion sensor with a white dome"> | **HC-SR505** motion sensor (PIR), 100° field of view, range up to 3 m. The photo shows the larger HC-SR501. | `PIR/` | D1 | motion is detected |
| <img src="img/sound.jpg" width="90" alt="Red sound sensor module with a microphone"> | **Sound sensor** with a capacitive microphone | `Sound_Sensor/` | D1 | there is noise |
| <img src="img/water_sensor.png" width="90" alt="Red liquid level sensor with parallel tracks"> | **SE045** analog liquid level sensor | `Water_Sensor/` | A0, power from D1 | the reading is above 400 |
| <img src="img/MQ-135.png" width="90" alt="MQ-135 gas sensor on a blue board"> | **MQ-135** air quality sensor (benzene, ammonia, CO<sub>2</sub>) | `Gas_Sensor/` | A0 | the reading is above 1000 |
| <img src="img/magnetic.jpg" width="90" alt="White magnetic contact sensor with a cable"> | **MC-38** magnetic contact for a door or window | `Reed_Switch/` | D1 | the door or window opens |
| <img src="img/esp8266.jpg" width="90" alt="ESP8266 board with a USB port"> | **ESP8266** board with Wi-Fi | all | | |

Pinouts of both PIR sensors are in `Pin_out/`, and datasheets in `Datasheet/`.

## API reference

The table uses `gas` as an example. The same addresses exist for `motion`, `reedswitch`, `sound` and `water`.

| Request | What it does |
|---|---|
| `GET /gas` | returns all readings as JSON |
| `POST /gas` | adds a reading from the form field `value` |
| `GET /specgas/<id>` | returns one reading |
| `PUT /specgas/<id>` | changes a reading, new value in the form field `value` |
| `DELETE /specgas/<id>` | deletes a reading |

For the thesis, the API ran on Heroku.

## Privacy

Readings go only to your own MySQL database. The API has no login, so anyone who can reach its address can read, change and delete readings. Keep it in your home network or put your own access control in front of it. The app only checks whether the phone is online and sends nothing.

## Tech stack

- ESP8266 with Arduino sketches (C++)
- Python, Flask, PyMySQL and MySQL
- Android app in Java: AppCompat, Material Components, ConstraintLayout, Gradle (Kotlin DSL)

## Development

The API has tests that need neither a database nor a network. GitHub Actions runs them on every pull request.

```bash
python3 -m pip install flask pymysql pytest
python3 -m pytest -q
```

| Path | What is inside |
|---|---|
| `PIR/`, `Sound_Sensor/`, `Water_Sensor/`, `Gas_Sensor/`, `Reed_Switch/` | ESP8266 sketches |
| `Security_System_API/` | Flask API (`app.py`) and an unfinished helper script for creating tables (`db.py`), which does not run yet |
| `Security_System_App/` | Android app |
| `tests/` | API tests |
| `Datasheet/`, `Pin_out/`, `Sensor_Analysis/` | datasheets, pinouts, CO<sub>2</sub> tables (in Polish) |

## Project status

Finished student project, with low activity. It is not a certified alarm, so do not use it in place of a smoke or gas detector. Known limitations of the code in this repository:

- The sketches do not connect to Wi-Fi and do not send readings to the API.
- The app shows the layout only: it does not download data, so the status stays "Unknown".
- The gas sketch compares the raw sensor reading (0 to 1023) with limits given in ppm, so it needs calibration.

## License

MIT, see [LICENSE](LICENSE). Datasheets and photos of the parts belong to their owners.
