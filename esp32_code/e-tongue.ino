#include <WiFi.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include <DHT.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// WiFi credentials
const char* ssid = "Mad";
const char* password = "123madhu";

// Flask server URL
const char* serverURL = "http://172.20.10.3:4005/api/sensor-data";

// Sensor pins
#define DHT_PIN 4
#define DHT_TYPE DHT11
#define TDS_PIN 34
#define GAS_PIN 35

// TCS3200 Color Sensor pins
#define S0 14
#define S1 15
#define S2 16
#define S3 17
#define OUT 18
#define OE 19

// Sensor objects
DHT dht(DHT_PIN, DHT_TYPE);
LiquidCrystal_I2C lcd(0x27, 16, 2); // I2C address 0x27, 16x2 display

// Sensor data structure
struct SensorData {
  float temperature;
  float humidity;
  float tds;
  float gas;
  uint16_t color_r;
  uint16_t color_g;
  uint16_t color_b;
  float ph;
};

SensorData sensorData;

void setup() {
  Serial.begin(115200);
  
  // Initialize sensors
  dht.begin();
  lcd.init();
  lcd.backlight();
  
  // Initialize TCS3200 Color Sensor
  pinMode(S0, OUTPUT);
  pinMode(S1, OUTPUT);
  pinMode(S2, OUTPUT);
  pinMode(S3, OUTPUT);
  pinMode(OUT, INPUT);
  pinMode(OE, OUTPUT);
  
  // Set frequency scaling to 20% (S0=HIGH, S1=LOW)
  digitalWrite(S0, HIGH);
  digitalWrite(S1, LOW);
  
  // Enable output (OE=LOW enables output)
  digitalWrite(OE, LOW);
  
  Serial.println("TCS3200 Color sensor initialized");
  
  // Initialize WiFi
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(1000);
    Serial.println("Connecting to WiFi...");
  }
  Serial.println("WiFi connected!");
  Serial.print("IP address: ");
  Serial.println(WiFi.localIP());
  
  // Display welcome message
  lcd.setCursor(0, 0);
  lcd.print("E-Tongue System");
  lcd.setCursor(0, 1);
  lcd.print("Initializing...");
  
  delay(2000);
}

void loop() {
  // Read sensor data
  readSensorData();
  
  // Display on LCD
  displayOnLCD();
  
  // Send data to Flask server
  sendToServer();
  
  // Wait before next reading
  delay(2000);
}

void readSensorData() {
  // Read DHT11 (Temperature and Humidity)
  sensorData.temperature = dht.readTemperature();
  sensorData.humidity = dht.readHumidity();
  
  // Read TDS sensor
  int tdsRaw = analogRead(TDS_PIN);
  sensorData.tds = map(tdsRaw, 0, 4095, 0, 1000); // Convert to ppm
  
  // Read Gas sensor
  int gasRaw = analogRead(GAS_PIN);
  sensorData.gas = map(gasRaw, 0, 4095, 0, 2000); // Convert to ppm
  
  // Read Color sensor (TCS3200)
  readTCS3200();
  
  // Calculate pH (simplified calculation based on TDS and other factors)
  sensorData.ph = calculatePH();
  
  // Print to serial for debugging
  Serial.println("=== Sensor Readings ===");
  Serial.print("Temperature: "); Serial.print(sensorData.temperature); Serial.println(" °C");
  Serial.print("Humidity: "); Serial.print(sensorData.humidity); Serial.println(" %");
  Serial.print("TDS: "); Serial.print(sensorData.tds); Serial.println(" ppm");
  Serial.print("Gas: "); Serial.print(sensorData.gas); Serial.println(" ppm");
  Serial.print("Color R: "); Serial.print(sensorData.color_r);
  Serial.print(" G: "); Serial.print(sensorData.color_g);
  Serial.print(" B: "); Serial.println(sensorData.color_b);
  Serial.print("pH: "); Serial.print(sensorData.ph); Serial.println();
  Serial.println("=====================");
}

void displayOnLCD() {
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("T:"); lcd.print(sensorData.temperature, 1); lcd.print("C ");
  lcd.print("H:"); lcd.print(sensorData.humidity, 1); lcd.print("%");
  
  lcd.setCursor(0, 1);
  lcd.print("TDS:"); lcd.print(sensorData.tds, 0); lcd.print(" ");
  lcd.print("pH:"); lcd.print(sensorData.ph, 1);
}

void sendToServer() {
  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;
    http.begin(serverURL);
    http.addHeader("Content-Type", "application/json");
    
    // Create JSON payload
    DynamicJsonDocument doc(1024);
    doc["temperature"] = sensorData.temperature;
    doc["humidity"] = sensorData.humidity;
    doc["tds"] = sensorData.tds;
    doc["gas"] = sensorData.gas;
    doc["color_r"] = sensorData.color_r;
    doc["color_g"] = sensorData.color_g;
    doc["color_b"] = sensorData.color_b;
    doc["ph"] = sensorData.ph;
    
    String jsonString;
    serializeJson(doc, jsonString);
    
    int httpResponseCode = http.POST(jsonString);
    
    if (httpResponseCode > 0) {
      String response = http.getString();
      Serial.println("HTTP Response Code: " + String(httpResponseCode));
      Serial.println("Response: " + response);
    } else {
      Serial.println("Error on HTTP request");
    }
    
    http.end();
  } else {
    Serial.println("WiFi not connected");
  }
}

float calculatePH() {
  // Simplified pH calculation based on TDS and other factors
  // This is a basic approximation - in real applications, you'd use a proper pH sensor
  
  float basePH = 7.0;
  
  // Adjust pH based on TDS (higher TDS might indicate more dissolved substances)
  if (sensorData.tds > 500) {
    basePH -= 0.5;
  } else if (sensorData.tds > 300) {
    basePH -= 0.2;
  }
  
  // Adjust pH based on gas levels (some gases can affect pH)
  if (sensorData.gas > 1000) {
    basePH -= 0.3;
  } else if (sensorData.gas > 500) {
    basePH -= 0.1;
  }
  
  // Add some randomness to simulate different water types
  basePH += random(-20, 21) / 100.0;
  
  // Ensure pH stays within reasonable bounds
  if (basePH < 2.0) basePH = 2.0;
  if (basePH > 12.0) basePH = 12.0;
  
  return basePH;
}

// TCS3200 Color Sensor Functions
void readTCS3200() {
  // Read Red
  digitalWrite(S2, LOW);
  digitalWrite(S3, LOW);
  sensorData.color_r = pulseIn(OUT, LOW);
  
  // Read Green
  digitalWrite(S2, HIGH);
  digitalWrite(S3, HIGH);
  sensorData.color_g = pulseIn(OUT, LOW);
  
  // Read Blue
  digitalWrite(S2, LOW);
  digitalWrite(S3, HIGH);
  sensorData.color_b = pulseIn(OUT, LOW);
  
  // Normalize values to 0-255 range
  // TCS3200 returns frequency values, we need to convert them
  sensorData.color_r = map(sensorData.color_r, 0, 1000, 0, 255);
  sensorData.color_g = map(sensorData.color_g, 0, 1000, 0, 255);
  sensorData.color_b = map(sensorData.color_b, 0, 1000, 0, 255);
  
  // Ensure values are within bounds
  sensorData.color_r = constrain(sensorData.color_r, 0, 255);
  sensorData.color_g = constrain(sensorData.color_g, 0, 255);
  sensorData.color_b = constrain(sensorData.color_b, 0, 255);
}

// Function to simulate different water types (for testing)
void simulateWaterType(String waterType) {
  if (waterType == "neem") {
    sensorData.tds = random(100, 200);
    sensorData.gas = random(150, 300);
    sensorData.ph = random(65, 75) / 10.0;
    sensorData.color_r = random(200, 255);
    sensorData.color_g = random(100, 150);
    sensorData.color_b = random(50, 100);
  } else if (waterType == "tamarind") {
    sensorData.tds = random(300, 500);
    sensorData.gas = random(200, 400);
    sensorData.ph = random(20, 30) / 10.0;
    sensorData.color_r = random(150, 200);
    sensorData.color_g = random(100, 150);
    sensorData.color_b = random(50, 100);
  } else if (waterType == "turmeric") {
    sensorData.tds = random(150, 250);
    sensorData.gas = random(100, 250);
    sensorData.ph = random(60, 70) / 10.0;
    sensorData.color_r = random(200, 255);
    sensorData.color_g = random(200, 255);
    sensorData.color_b = random(50, 100);
  }
  // Add more water types as needed
}
