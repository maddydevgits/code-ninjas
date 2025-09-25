# E-Tongue Hardware Circuit Diagram

## ESP32 Pin Connections

```
ESP32 Development Board
├── GPIO 4  → DHT11 Data Pin
├── GPIO 34 → TDS Sensor Analog Output
├── GPIO 35 → Gas Sensor Analog Output
├── GPIO 14 → TCS3200 S0
├── GPIO 15 → TCS3200 S1
├── GPIO 16 → TCS3200 S2
├── GPIO 17 → TCS3200 S3
├── GPIO 18 → TCS3200 OUT
├── GPIO 19 → TCS3200 OE
├── GPIO 21 → I2C SDA (LCD)
├── GPIO 22 → I2C SCL (LCD)
├── 3.3V    → Power for all sensors
└── GND     → Ground for all components
```

## Component Details

### DHT11 Temperature & Humidity Sensor
- VCC: 3.3V
- Data: GPIO 4
- GND: Ground
- Pull-up resistor: 4.7kΩ between VCC and Data

### TDS Sensor (Total Dissolved Solids)
- VCC: 3.3V
- Signal: GPIO 34 (Analog)
- GND: Ground
- Note: TDS sensors typically output 0-2.3V

### Gas Sensor (MQ series)
- VCC: 5V (or 3.3V depending on model)
- Signal: GPIO 35 (Analog)
- GND: Ground
- Note: Some MQ sensors require 5V for heater

### TCS3200 Color Sensor
- VCC: 3.3V or 5V
- GND: Ground
- S0: GPIO 14
- S1: GPIO 15
- S2: GPIO 16
- S3: GPIO 17
- OUT: GPIO 18
- OE: GPIO 19

### 16x2 I2C LCD Display
- VCC: 5V (or 3.3V depending on model)
- SDA: GPIO 21
- SCL: GPIO 22
- GND: Ground

## Power Requirements

- ESP32: 3.3V (built-in regulator from 5V USB)
- DHT11: 3.3V
- TDS Sensor: 3.3V
- Gas Sensor: 3.3V or 5V (check datasheet)
- TCS3200 Color Sensor: 3.3V or 5V
- LCD Display: 3.3V or 5V (check datasheet)

## I2C Addresses

- LCD Display: 0x27 (default, may vary)

## Circuit Layout Tips

1. Use a breadboard for easy prototyping
2. Keep sensor wires short to reduce noise
3. Use separate power rails for analog sensors
4. Add decoupling capacitors near power pins
5. Use twisted pair wires for I2C connections
6. Keep analog sensors away from digital components

## Troubleshooting

### Common Issues:
1. **I2C devices not detected**: Check wiring and addresses
2. **Analog readings unstable**: Check power supply and grounding
3. **DHT11 not responding**: Check pull-up resistor
4. **LCD not displaying**: Check power voltage and I2C address

### Testing Steps:
1. Test each sensor individually
2. Check I2C scanner for device addresses
3. Verify analog readings with multimeter
4. Test WiFi connectivity
5. Check serial output for debug information
