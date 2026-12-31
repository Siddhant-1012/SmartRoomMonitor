#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <DHT.h>

// ---------------------
// DHT
// ---------------------
#define DHTPIN 2
#define DHTTYPE DHT11

// ---------------------
// Analog Sensors
// ---------------------
#define LDR_PIN A0
#define MQ135_PIN A1
#define MQ3_PIN A2

// ---------------------
// LEDs
// ---------------------
#define RED_PIN 9
#define GREEN_PIN 10
#define BLUE_PIN 11

// ---------------------
// Buzzer
// ---------------------
#define BUZZER_PIN 8

// ---------------------
// Objects
// ---------------------
DHT dht(DHTPIN, DHTTYPE);
LiquidCrystal_I2C lcd(0x27,16,2);

// ---------------------
// Variables
// ---------------------

float temperature;
float humidity;

int lightValue;
int airValue;
int alcoholValue;

String roomStatus;
String lightStatus;
String airStatus;
String alcoholStatus;
void setup()
{
  Serial.begin(9600);

  dht.begin();

  lcd.init();
  lcd.backlight();

  pinMode(RED_PIN,OUTPUT);
  pinMode(GREEN_PIN,OUTPUT);
  pinMode(BLUE_PIN,OUTPUT);

  pinMode(BUZZER_PIN,OUTPUT);

  digitalWrite(RED_PIN,LOW);
  digitalWrite(GREEN_PIN,LOW);
  digitalWrite(BLUE_PIN,LOW);

  noTone(BUZZER_PIN);

  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("SMART ROOM");

  lcd.setCursor(0,1);
  lcd.print("MONITOR");

  delay(2500);
}
void loop()
{

//-------------------
// Read Sensors
//-------------------

temperature = dht.readTemperature();
humidity = dht.readHumidity();
if (isnan(temperature) || isnan(humidity))
{
  Serial.println("DHT Sensor Error!");
  return;
}

lightValue = analogRead(LDR_PIN);
if(lightValue < 300)
    lightStatus = "Dark";
else if(lightValue < 700)
    lightStatus = "Normal";
else
    lightStatus = "Bright";

airValue = analogRead(MQ135_PIN);

alcoholValue = analogRead(MQ3_PIN);

//-------------------
// Air Status
//-------------------
if (airValue <= 200)
{
    airStatus = "GOOD";
}
else if (airValue <= 400)
{
    airStatus = "AVERAGE";
}
else
{
    airStatus = "BAD";
}
//-------------------
// Alcohol Status
//-------------------

if (alcoholValue <= 300)
{
    alcoholStatus = "GOOD";
}
else if (alcoholValue <= 500)
{
    alcoholStatus = "AVERAGE";
}
else
{
    alcoholStatus = "BAD";
}
//-------------------
// Overall Room Status
//-------------------

if(airStatus=="GOOD" && alcoholStatus=="GOOD")
{
    roomStatus="SAFE";
}
else if(airStatus=="BAD" || alcoholStatus=="BAD")
{
    roomStatus="DANGER";
}
else
{
    roomStatus="WARNING";
}

//=====================================================
// LED + BUZZER (MOVE HERE)
//=====================================================

digitalWrite(RED_PIN, LOW);
digitalWrite(GREEN_PIN, LOW);
digitalWrite(BLUE_PIN, LOW);

noTone(BUZZER_PIN);

if(airStatus=="GOOD" && alcoholStatus=="GOOD")
{
    digitalWrite(GREEN_PIN,HIGH);
}
else if(

(airStatus=="GOOD" && alcoholStatus=="AVERAGE") ||

(airStatus=="AVERAGE" && alcoholStatus=="GOOD") ||

(airStatus=="AVERAGE" && alcoholStatus=="AVERAGE") ||

(airStatus=="GOOD" && alcoholStatus=="BAD") ||

(airStatus=="BAD" && alcoholStatus=="GOOD")

)
{
    digitalWrite(BLUE_PIN,HIGH);
}
else
{
    digitalWrite(RED_PIN,HIGH);

    tone(BUZZER_PIN,1000);
}

//=====================================================
// SERIAL
//=====================================================

//-------------------
// Serial Monitor
//-------------------
Serial.print(temperature);
Serial.print(",");

Serial.print(humidity);
Serial.print(",");

Serial.print(lightValue);
Serial.print(",");

Serial.print(airValue);
Serial.print(",");

Serial.println(alcoholValue);
//-------------------
// Serial Monitor
//-------------------
Serial.print(temperature);
Serial.print(",");

Serial.print(humidity);
Serial.print(",");

Serial.print(lightValue);
Serial.print(",");

Serial.print(airValue);
Serial.print(",");

Serial.println(alcoholValue);
//-------------------
// LCD PAGE 1
//-------------------

lcd.clear();

lcd.setCursor(0,0);
lcd.print("Temp:");
lcd.print(temperature,1);
lcd.print((char)223);
lcd.print("C");

lcd.setCursor(0,1);
lcd.print("Hum :");
lcd.print(humidity,0);
lcd.print("%");

delay(2000);

//-------------------
// LCD PAGE 2
//-------------------

lcd.clear();

lcd.setCursor(0,0);
lcd.print("Light:");
lcd.print(lightValue);

lcd.setCursor(0,1);
lcd.print(lightStatus);

delay(2000);

//-------------------
// LCD PAGE 3
//-------------------

lcd.clear();

lcd.setCursor(0,0);
lcd.print("Air:");
lcd.print(airValue);

lcd.setCursor(0,1);
lcd.print(airStatus);

delay(2000);

//-------------------
// LCD PAGE 4
//-------------------

lcd.clear();

lcd.setCursor(0,0);
lcd.print("Alc:");
lcd.print(alcoholValue);

lcd.setCursor(0,1);
lcd.print(alcoholStatus);

delay(2000);

//-------------------
// LCD PAGE 5
//-------------------

lcd.clear();

lcd.setCursor(0,0);
lcd.print("ROOM STATUS");

lcd.setCursor(0,1);
lcd.print(roomStatus);

delay(2000);

}
