# Security System ESP8266

**Home security monitoring system on ESP8266 · Domowy system monitoringu bezpieczeństwa na ESP8266**

![License](https://img.shields.io/github/license/pi0trdotsys/Security-System-ESP8266)

<h2>📱 Security System based on ESP8266</h2>

<img src="img/esp8266.jpg" width="200px"> <p><p>This ESP8266-based security system was developed as a bachelor’s thesis project at Wrocław University of Science and Technology and received a grade of 5 (A, Excellent). It provides real-time alerts for potential safety hazards, including:</p>

<ul> 

  <li> Fire detection alerts</li> 
  <li> CO<sub>2</sub> detection alerts</li> 
  <li> Water leak detection alerts</li> 
  <li> Motion detection alerts</li> 
  <li> Noise detection alerts</li> 
  
</ul> 

<h3>🌐 API (Flask)</h3> 

<p>The system communicates through an API built with Flask, hosted on Heroku. This API enables secure and efficient data exchange between the ESP8266 and the user interface.</p> 

<h3>🛠 Sensors Used</h3> 

<p>The security system utilizes the following sensors:</p> 

<ul> 
  
  <li>PIR Motion Sensor HC-SR505 with a 100° field of view and detection range up to 3 meters</li>
  <img src="img/pir.jpg" width="120px">
  <li>Analog Liquid Level Sensor SE045</li>
    <img src="img/water_sensor.png" width="120px">
  <li>Air Quality Sensor MQ-135 for detecting pollutants like benzene, ammonia (NH<sub>3</sub>), and carbon dioxide (CO<sub>2</sub>)</li>
  <img src="img/MQ-135.png" width="120px">
  <li>Sound Sensor with a built-in capacitive microphone</li>
  <img src="img/sound.jpg" width="120px">
  <li>MC-38 Magnetic Door/Window Contact Sensor</li>
  <img src="img/magnetic.jpg" width="120px"> </ul>
  
  <h3>📸 Screenshots</h3> 
  <p> <img src="img/1.jpg" width="200px"> 
    <img src="img/2.jpg" width="200px"> 
    <img src="img/3.jpg" width="200px"> 
  </p>

## Features
- Real-time alerts for fire, CO<sub>2</sub>, water leak, motion and noise events, plus a door/window reed switch.
- Flask API (`Security_System_API/`) with `GET`/`POST` endpoints per sensor (`/gas`, `/motion`, `/reedswitch`, `/sound`, `/water`) and per-record `GET`/`PUT`/`DELETE` endpoints (e.g. `/specgas/<id>`), backed by a MySQL database through PyMySQL.
- Android app (`Security_System_App/`) as the user interface.
- Example ESP8266 sketches for each sensor: `PIR/`, `Water_Sensor/`, `Gas_Sensor/`, `Sound_Sensor/`, `Reed_Switch/`.
- Datasheets (`Datasheet/`), sensor pinouts (`Pin_out/`) and a CO<sub>2</sub> concentration reference (`Sensor_Analysis/`).

## Tech stack
- ESP8266 (Arduino sketches)
- Python, Flask, PyMySQL (API)
- Android app in Java, Gradle (Kotlin DSL), minSdk 24, compileSdk 33, AppCompat, Material Components, ConstraintLayout

## Getting started
- Firmware: open the sketch for the sensor you use (e.g. `PIR/PIR.ino`) in the Arduino IDE and upload it to the ESP8266.
- API: install Flask and PyMySQL, configure your own database connection in `Security_System_API/db.py`, then run `Security_System_API/app.py`.
- Android app: open `Security_System_App/` in Android Studio, or build with `./gradlew assembleDebug` from that folder.

## Project status
Archived-style student project (bachelor's thesis), low activity.

## License
MIT — see [LICENSE](LICENSE)
