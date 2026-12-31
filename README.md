# 🏠 Smart Room Monitoring System

## 📌 Overview

The **Smart Room Monitoring System** is an IoT-based project developed using **Arduino Uno** and **Python**. It continuously monitors environmental conditions such as **temperature, humidity, light intensity, air quality, and alcohol concentration**, displays the readings on both an **LCD** and a **Python dashboard**, and stores the data in a CSV file for future analysis.

The system also provides real-time alerts whenever unsafe conditions are detected.

---

# ✨ Features

- 🌡 Real-time Temperature Monitoring
- 💧 Humidity Monitoring
- 💡 Light Intensity Detection
- 🌫 Air Quality Monitoring (MQ135)
- 🍺 Alcohol Detection (MQ3)
- 📊 Live Python Dashboard
- 📈 Real-time Graph Visualization
- 💾 Automatic CSV Data Logging
- 🔔 Buzzer Alert for Dangerous Conditions
- 🚦 Room Status Indicator (Safe / Warning / Danger)
- 📟 Live LCD Display

---

# 🛠 Hardware Used

- Arduino Uno
- DHT11 Temperature & Humidity Sensor
- MQ135 Air Quality Sensor
- MQ3 Alcohol Sensor
- LDR (Light Dependent Resistor)
- 16×2 I2C LCD Display
- Active Buzzer
- LEDs
- Breadboard
- Jumper Wires
- USB Cable

---

# 💻 Software Used

- Arduino IDE
- Python 3.x
- CustomTkinter
- Matplotlib
- PySerial

---

# 📂 Project Structure

```
SmartRoomMonitor/
│
├── dashboard.py
├── SmartRoomMonitor.ino
├── sensor_log.csv
├── requirements.txt
├── README.md
└── Images
    
```

---

# ⚙️ Python Libraries

Install the required libraries using:

```bash
pip install -r requirements.txt
```

or install them manually:

```bash
pip install customtkinter matplotlib pyserial
```

---

# 🚀 How to Run

1. Upload the Arduino code to the Arduino Uno.
2. Connect the Arduino to the PC via USB.
3. Update the COM port in `dashboard.py` if necessary.
4. Install the required Python libraries.
5. Run:

```bash
python dashboard.py
```

6. Observe the live dashboard, graphs, LCD updates, and alerts.

---

# 📊 Dashboard Features

- Live Sensor Readings
- Real-Time Graph Selection
- Room Status Display
- Sensor Statistics
- Alert History
- Connection Status
- CSV Data Logging

---

# 📈 Data Logging

Sensor readings are automatically saved into:

```
sensor_log.csv
```

Each record contains:

- Time
- Temperature
- Humidity
- Light
- Air Quality
- Alcohol Level

---

# Images
<img width="1280" height="960" alt="WhatsApp Image 2026-12-31 at 4 11 54 PM" src="https://github.com/user-attachments/assets/edcfef7e-1e5a-405f-ba46-53ab32fe192c" />
![Uploading WhatsApp Image 2026-12-31 at 4.12.50 PM.jpeg…]()
<img width="433" height="561" alt="Log" src="https://github.com/user-attachments/assets/86271270-5832-484a-a720-c48c78304fdf" />
<img width="1323" height="720" alt="Dashboard" src="https://github.com/user-attachments/assets/cbad2288-dc39-4fb2-9f5f-7703eb383d5c" />
<img width="1311" height="700" alt="Dashboard(Warning)" src="https://github.com/user-attachments/assets/b4b0a72c-987a-4b61-b8f7-abc312924160" />


# 🔒 Room Status Logic

| Status | Condition |
|---------|-----------|
| 🟢 Safe | Air Quality and Alcohol levels are normal |
| 🟡 Warning | Moderate sensor values |
| 🔴 Danger | Air Quality or Alcohol exceeds threshold |

---



# 🔮 Future Improvements

- Wi-Fi / IoT Integration
- Cloud Database
- Mobile Application
- Email/SMS Notifications
- Remote Monitoring
- Machine Learning Based Prediction

---

# 🎯 Applications

- Smart Homes
- Laboratories
- Offices
- Classrooms
- Warehouses
- Indoor Air Quality Monitoring

---

# 👨‍💻 Author

**Siddhant Seth**

First Year B.E. Electrical Engineering

Thapar Institute of Engineering & Technology

---

# 📜 License

This project is intended for educational and learning purposes.
