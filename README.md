# E-Tongue Water Analysis System

An intelligent water quality analysis system using ESP32 sensors and a Flask web application for real-time monitoring and analysis of different water types.

## Features

- **Real-time Sensor Monitoring**: Temperature, Humidity, TDS, Gas levels, and Color analysis
- **Water Type Analysis**: Support for Neem, Tulasi, Gandham, Tamarind, Turmeric, and Mint water
- **Web Dashboard**: Modern responsive interface with Tailwind CSS
- **Data Visualization**: Real-time charts and quality scoring
- **LCD Display**: Local sensor readings display on ESP32

## Hardware Components

- ESP32 Development Board
- DHT11 Temperature & Humidity Sensor
- TDS (Total Dissolved Solids) Sensor
- Gas Sensor (MQ series)
- TCS34725 Color Sensor
- 16x2 I2C LCD Display
- Jumper wires and breadboard

## Software Components

- **Backend**: Python Flask web application
- **Frontend**: HTML/CSS/JavaScript with Tailwind CSS
- **Microcontroller**: Arduino IDE with ESP32 support
- **Data Visualization**: Chart.js for real-time graphs

## Installation

### 1. Flask Application Setup

```bash
# Navigate to the project directory
cd e-tongue

# Install Python dependencies
pip install -r requirements.txt

# Run the Flask application
python app.py
```

The web application will be available at `http://localhost:5000`

### 2. ESP32 Setup

1. Install Arduino IDE
2. Install ESP32 board support package
3. Install required libraries:
   - DHT sensor library
   - LiquidCrystal I2C
   - Adafruit TCS34725
   - ArduinoJson
   - WiFi (included with ESP32)

4. Update WiFi credentials in the Arduino code:
   ```cpp
   const char* ssid = "YOUR_WIFI_SSID";
   const char* password = "YOUR_WIFI_PASSWORD";
   ```

5. Update Flask server URL:
   ```cpp
   const char* serverURL = "http://YOUR_COMPUTER_IP:5000/api/sensor-data";
   ```

6. Upload the code to ESP32

## Hardware Connections

### ESP32 Pin Connections

| Component | ESP32 Pin | Notes |
|-----------|-----------|-------|
| DHT11 Data | GPIO 4 | Temperature & Humidity |
| TDS Sensor | GPIO 34 | Analog input |
| Gas Sensor | GPIO 35 | Analog input |
| Color Sensor SDA | GPIO 21 | I2C Data |
| Color Sensor SCL | GPIO 22 | I2C Clock |
| LCD SDA | GPIO 21 | I2C Data (shared) |
| LCD SCL | GPIO 22 | I2C Clock (shared) |

### Power Connections

- VCC: 3.3V or 5V (depending on sensor requirements)
- GND: Ground

## Usage

1. **Power on the ESP32** and ensure it connects to WiFi
2. **Open the web dashboard** in your browser
3. **Monitor real-time sensor data** on the dashboard
4. **Select water types** for analysis
5. **View analysis results** including quality scores and recommendations

## Water Types Supported

- **Neem Water**: Traditional medicinal water with antibacterial properties
- **Tulasi Water**: Holy basil water with antioxidant properties
- **Gandham Water**: Fragrant water with aromatic compounds
- **Tamarind Water**: Acidic water with high vitamin C content
- **Turmeric Water**: Golden water with anti-inflammatory properties
- **Mint Water**: Refreshing water with cooling properties

## API Endpoints

- `GET /` - Main dashboard
- `GET /api/sensor-data` - Get current sensor readings
- `POST /api/sensor-data` - Update sensor data from ESP32
- `POST /api/analyze-water` - Analyze specific water type
- `GET /api/water-types` - Get available water types

## Quality Scoring Algorithm

The system calculates water quality based on:
- Temperature (optimal range: 20-25°C)
- TDS levels (lower is better for drinking water)
- Gas contamination levels
- pH balance (closer to 7 is better)
- Color analysis

## Troubleshooting

### Common Issues

1. **ESP32 not connecting to WiFi**
   - Check SSID and password
   - Ensure WiFi network is 2.4GHz (ESP32 doesn't support 5GHz)

2. **Sensors not reading**
   - Check wiring connections
   - Verify sensor power supply
   - Check I2C addresses for LCD and color sensor

3. **Web dashboard not updating**
   - Ensure ESP32 and computer are on same network
   - Check Flask server URL in Arduino code
   - Verify Flask server is running

### Debug Mode

Enable serial monitoring in Arduino IDE to see debug output:
- Sensor readings
- WiFi connection status
- HTTP request responses

## Future Enhancements

- Machine learning integration for better water classification
- Mobile app development
- Database storage for historical data
- Email/SMS alerts for water quality issues
- Integration with IoT platforms

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Contact

For questions or support, please contact the development team.
