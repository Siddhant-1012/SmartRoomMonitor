import os
import csv
import serial
import time
import customtkinter as ctk
from tkinter import messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ==========================================
# Arduino Connection
# ==========================================

PORT = "COM7"
BAUD = 9600

try:
    arduino = serial.Serial(PORT, BAUD, timeout=1)
    time.sleep(2)
    SERIAL_CONNECTED = True
except Exception:
    arduino = None
    SERIAL_CONNECTED = False

# ==========================================
# CSV Log File
# ==========================================

CSV_FILE = "sensor_log.csv"

csv_exists = os.path.isfile(CSV_FILE)

csvFile = open(
    CSV_FILE,
    "a",
    newline=""
)

writer = csv.writer(csvFile)

if not csv_exists:

    writer.writerow([
        "Time",
        "Temperature",
        "Humidity",
        "Light",
        "Air",
        "Alcohol"
    ])

# ==========================================
# Theme
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ==========================================
# Main Window
# ==========================================

app = ctk.CTk()

app.title("Smart Room Monitor")

app.geometry("1350x760")

app.resizable(False, False)

# ==========================================
# Header
# ==========================================

header = ctk.CTkFrame(app)

header.pack(
    fill="x",
    padx=15,
    pady=10
)

title = ctk.CTkLabel(
    header,
    text="🏠 SMART ROOM MONITOR",
    font=("Arial", 30, "bold")
)

title.pack(pady=15)

# ==========================================
# Main Container
# ==========================================

mainFrame = ctk.CTkFrame(app)

mainFrame.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)

# ==========================================
# Left Panel
# ==========================================

leftFrame = ctk.CTkFrame(
    mainFrame,
    width=340
)
leftFrame.pack(
    side="left",
    fill="y",
    padx=10,
    pady=10
)

leftFrame.pack_propagate(False)

# ==========================================
# Right Panel
# ==========================================

rightFrame = ctk.CTkFrame(mainFrame)

rightFrame.pack(
    side="right",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# ==========================================
# Graph Title
# ==========================================

graphTitle = ctk.CTkLabel(
    rightFrame,
    text="📈 Live Sensor Graph",
    font=("Arial", 24, "bold")
)

graphTitle.pack(pady=(15,5))

# ==========================================
# Graph Selection
# ==========================================

selectedGraph = ctk.StringVar(value="Temperature")

graphMenu = ctk.CTkOptionMenu(
    rightFrame,
    variable=selectedGraph,
    values=[
        "Temperature",
        "Humidity",
        "Light",
        "Air",
        "Alcohol"
    ],
    width=180
)

graphMenu.pack(pady=10)

# ==========================================
# Matplotlib Graph
# ==========================================

fig = Figure(
    figsize=(8,5),
    dpi=100
)

ax = fig.add_subplot(111)

line, = ax.plot(
    [],
    [],
    linewidth=3,
    marker="o",
    markersize=4
)

ax.grid(True)

ax.set_title("Temperature")

ax.set_xlabel("Samples")

ax.set_ylabel("Value")

canvas = FigureCanvasTkAgg(
    fig,
    master=rightFrame
)

canvas.get_tk_widget().pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# ==========================================
# Temperature
# ==========================================

tempTitle = ctk.CTkLabel(
    leftFrame,
    text="🌡 Temperature",
    font=("Arial",20,"bold")
)

tempTitle.pack(pady=(20,5))

tempValue = ctk.CTkLabel(
    leftFrame,
    text="-- °C",
    font=("Arial",30)
)

tempValue.pack()

# ==========================================
# Humidity
# ==========================================

humTitle = ctk.CTkLabel(
    leftFrame,
    text="💧 Humidity",
    font=("Arial",20,"bold")
)

humTitle.pack(pady=(20,5))

humValue = ctk.CTkLabel(
    leftFrame,
    text="-- %",
    font=("Arial",30)
)

humValue.pack()
# ==========================================
# Light
# ==========================================

lightTitle = ctk.CTkLabel(
    leftFrame,
    text="💡 Light",
    font=("Arial",20,"bold")
)

lightTitle.pack(pady=(20,5))

lightValue = ctk.CTkLabel(
    leftFrame,
    text="--",
    font=("Arial",30)
)

lightValue.pack()

# ==========================================
# Air Quality
# ==========================================

airTitle = ctk.CTkLabel(
    leftFrame,
    text="🌫 Air Quality",
    font=("Arial",20,"bold")
)

airTitle.pack(pady=(20,5))

airValue = ctk.CTkLabel(
    leftFrame,
    text="--",
    font=("Arial",28)
)

airValue.pack()

# ==========================================
# Alcohol
# ==========================================

alcTitle = ctk.CTkLabel(
    leftFrame,
    text="🍺 Alcohol",
    font=("Arial",20,"bold")
)

alcTitle.pack(pady=(20,5))

alcValue = ctk.CTkLabel(
    leftFrame,
    text="--",
    font=("Arial",28)
)

alcValue.pack()

# ==========================================
# Room Status
# ==========================================

statusTitle = ctk.CTkLabel(
    leftFrame,
    text="🏠 ROOM STATUS",
    font=("Arial",20,"bold")
)

statusTitle.pack(pady=(25,5))

statusValue = ctk.CTkLabel(
    leftFrame,
    text="SAFE",
    font=("Arial",32,"bold"),
    text_color="green"
)

statusValue.pack()

# ==========================================
# Last Update
# ==========================================

timeLabel = ctk.CTkLabel(
    leftFrame,
    text="Last Update : --:--:--",
    font=("Arial",16)
)

timeLabel.pack(pady=(20,5))

# ==========================================
# Connection Status
# ==========================================

connectionLabel = ctk.CTkLabel(
    leftFrame,
    text="● Connected" if SERIAL_CONNECTED else "● Disconnected",
    text_color="green" if SERIAL_CONNECTED else "red",
    font=("Arial",16)
)

connectionLabel.pack()

# ==========================================
# Statistics
# ==========================================

statsTitle = ctk.CTkLabel(
    leftFrame,
    text="📊 Statistics",
    font=("Arial",20,"bold")
)

statsTitle.pack(pady=(25,5))

statsLabel = ctk.CTkLabel(
    leftFrame,
    text="Waiting for data...",
    justify="left",
    font=("Arial",16)
)

statsLabel.pack()

# ==========================================
# Alert History
# ==========================================

alertTitle = ctk.CTkLabel(
    leftFrame,
    text="📜 Alert History",
    font=("Arial",18,"bold")
)

alertTitle.pack(pady=(20,5))

alertBox = ctk.CTkTextbox(
    leftFrame,
    width=300,
    height=130
)

alertBox.pack(pady=5)

# ==========================================
# Variables
# ==========================================

temperatureHistory = []
humidityHistory = []
lightHistory = []
airHistory = []
alcoholHistory = []

previousStatus = ""
dangerPopupShown = False
# ==========================================
# Read Arduino Data
# ==========================================

def readArduino():

    global SERIAL_CONNECTED

    if arduino is None:

        SERIAL_CONNECTED = False

        connectionLabel.configure(
            text="● Disconnected",
            text_color="red"
        )

        return None

    try:

        line = arduino.readline().decode().strip()

        if line == "":
            return None

        values = line.split(",")

        if len(values) != 5:

            connectionLabel.configure(
                text="● Waiting...",
                text_color="orange"
            )

            return None

        temperature = float(values[0])
        humidity = float(values[1])
        light = int(values[2])
        air = int(values[3])
        alcohol = int(values[4])

        SERIAL_CONNECTED = True

        connectionLabel.configure(
            text="● Connected",
            text_color="green"
        )

        return (
            temperature,
            humidity,
            light,
            air,
            alcohol
        )

    except Exception:

        SERIAL_CONNECTED = False

        connectionLabel.configure(
            text="● Disconnected",
            text_color="red"
        )

        return None


# ==========================================
# Sensor Status Function
# ==========================================

def sensorStatus(value, goodLimit, averageLimit):

    if value <= goodLimit:

        return "GOOD"

    elif value <= averageLimit:

        return "AVERAGE"

    else:

        return "BAD"


# ==========================================
# Add Alert
# ==========================================

def addAlert(message):

    currentTime = time.strftime("%H:%M:%S")

    alertBox.insert(
        "end",
        f"{currentTime}   {message}\n"
    )

    alertBox.see("end")


# ==========================================
# Update Graph
# ==========================================

def updateGraph(history, title, ylabel):

    line.set_data(
        range(len(history)),
        history
    )

    ax.set_title(title)

    ax.set_ylabel(ylabel)

    ax.relim()

    ax.autoscale_view()

    canvas.draw()


# ==========================================
# Dashboard Update
# ==========================================

def updateDashboard():

    global previousStatus
    global dangerPopupShown

    data = readArduino()

    if data is not None:

        temperature, humidity, light, air, alcohol = data
            # =====================================
        # Update Sensor Labels
        # =====================================

        tempValue.configure(
            text=f"{temperature:.1f} °C"
        )

        humValue.configure(
            text=f"{humidity:.1f} %"
        )

        lightValue.configure(
            text=str(light)
        )

        airState = sensorStatus(
            air,
            200,
            400
        )

        alcoholState = sensorStatus(
            alcohol,
            300,
            500
        )

        airValue.configure(
            text=f"{air} ({airState})"
        )

        alcValue.configure(
            text=f"{alcohol} ({alcoholState})"
        )

        # =====================================
        # Room Status
        # =====================================

        if airState == "GOOD" and alcoholState == "GOOD":

            roomStatus = "SAFE"
            statusColor = "green"

        elif airState == "BAD" or alcoholState == "BAD":

            roomStatus = "DANGER"
            statusColor = "red"

        else:

            roomStatus = "WARNING"
            statusColor = "orange"

        statusValue.configure(
            text=roomStatus,
            text_color=statusColor
        )

        # =====================================
        # Time
        # =====================================

        currentTime = time.strftime("%H:%M:%S")

        timeLabel.configure(
            text=f"Last Update : {currentTime}"
        )

        # =====================================
        # Alert History
        # =====================================

        if roomStatus != previousStatus:

            addAlert(roomStatus)

            previousStatus = roomStatus

        # =====================================
        # Danger Popup
        # =====================================

        if roomStatus == "DANGER":

            if not dangerPopupShown:

                messagebox.showwarning(
                    "Smart Room Monitor",
                    "Dangerous Air Quality Detected!"
                )

                dangerPopupShown = True

        else:

            dangerPopupShown = False

        # =====================================
        # CSV Logging
        # =====================================

        writer.writerow([
            currentTime,
            temperature,
            humidity,
            light,
            air,
            alcohol
        ])

        csvFile.flush()

        # =====================================
        # Store History
        # =====================================

        temperatureHistory.append(temperature)
        humidityHistory.append(humidity)
        lightHistory.append(light)
        airHistory.append(air)
        alcoholHistory.append(alcohol)

        if len(temperatureHistory) > 100:
            temperatureHistory.pop(0)

        if len(humidityHistory) > 100:
            humidityHistory.pop(0)

        if len(lightHistory) > 100:
            lightHistory.pop(0)

        if len(airHistory) > 100:
            airHistory.pop(0)

        if len(alcoholHistory) > 100:
            alcoholHistory.pop(0)

        # =====================================
        # Statistics
        # =====================================

        avgTemp = sum(temperatureHistory) / len(temperatureHistory)
        avgHum = sum(humidityHistory) / len(humidityHistory)
        avgLight = sum(lightHistory) / len(lightHistory)
        avgAir = sum(airHistory) / len(airHistory)
        avgAlcohol = sum(alcoholHistory) / len(alcoholHistory)

        statsLabel.configure(
            text=
            f"Max Temp : {max(temperatureHistory):.1f} °C\n"
            f"Min Temp : {min(temperatureHistory):.1f} °C\n"
            f"Avg Temp : {avgTemp:.1f} °C\n\n"
            f"Avg Humidity : {avgHum:.1f} %\n"
            f"Avg Light : {avgLight:.0f}\n"
            f"Avg Air : {avgAir:.0f}\n"
            f"Avg Alcohol : {avgAlcohol:.0f}"
        )

        # =====================================
        # Select Graph Data
        # =====================================

        graph = selectedGraph.get()

        if graph == "Temperature":

            history = temperatureHistory
            ylabel = "Temperature (°C)"

        elif graph == "Humidity":

            history = humidityHistory
            ylabel = "Humidity (%)"

        elif graph == "Light":

            history = lightHistory
            ylabel = "Light"

        elif graph == "Air":

            history = airHistory
            ylabel = "Air Quality"

        else:

            history = alcoholHistory
            ylabel = "Alcohol"

        updateGraph(
            history,
            graph,
            ylabel
        )

    # =====================================
    # Refresh Dashboard Every Second
    # =====================================

    app.after(
        1000,
        updateDashboard
    )


# ==========================================
# Close Program
# ==========================================

def closeProgram():

    try:
        csvFile.close()
    except:
        pass

    try:
        if arduino is not None:
            arduino.close()
    except:
        pass

    app.destroy()


# ==========================================
# Window Close Event
# ==========================================

app.protocol(
    "WM_DELETE_WINDOW",
    closeProgram
)

# ==========================================
# Start Dashboard
# ==========================================

updateDashboard()

# ==========================================
# Main Loop
# ==========================================

app.mainloop()

