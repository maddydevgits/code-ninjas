#!/usr/bin/env python3
"""
Test script for E-Tongue Flask application
This script simulates ESP32 sensor data for testing purposes
"""

import requests
import json
import time
import random
from datetime import datetime

# Flask server URL
BASE_URL = "http://localhost:4005"

def simulate_sensor_data():
    """Generate simulated sensor data"""
    return {
        "temperature": round(random.uniform(20, 30), 1),
        "humidity": round(random.uniform(40, 80), 1),
        "tds": round(random.uniform(100, 500), 0),
        "gas": round(random.uniform(100, 1000), 0),
        "color_r": random.randint(100, 255),
        "color_g": random.randint(100, 255),
        "color_b": random.randint(100, 255),
        "ph": round(random.uniform(4.0, 9.0), 1)
    }

def test_sensor_data_endpoint():
    """Test the sensor data endpoint"""
    print("Testing sensor data endpoint...")
    
    # Test GET request
    try:
        response = requests.get(f"{BASE_URL}/api/sensor-data")
        if response.status_code == 200:
            print("✓ GET /api/sensor-data successful")
            print(f"  Response: {response.json()}")
        else:
            print(f"✗ GET /api/sensor-data failed: {response.status_code}")
    except Exception as e:
        print(f"✗ GET /api/sensor-data error: {e}")
    
    # Test POST request
    try:
        sensor_data = simulate_sensor_data()
        response = requests.post(
            f"{BASE_URL}/api/sensor-data",
            json=sensor_data,
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 200:
            print("✓ POST /api/sensor-data successful")
            print(f"  Response: {response.json()}")
        else:
            print(f"✗ POST /api/sensor-data failed: {response.status_code}")
    except Exception as e:
        print(f"✗ POST /api/sensor-data error: {e}")

def test_water_analysis():
    """Test water analysis endpoint"""
    print("\nTesting water analysis endpoint...")
    
    water_types = ["neem", "tulasi", "gandham", "tamarind", "turmeric", "mint"]
    
    for water_type in water_types:
        try:
            response = requests.post(
                f"{BASE_URL}/api/analyze-water",
                json={"water_type": water_type},
                headers={"Content-Type": "application/json"}
            )
            if response.status_code == 200:
                result = response.json()
                print(f"✓ Analysis for {water_type}: Quality Score = {result['quality_score']}")
            else:
                print(f"✗ Analysis for {water_type} failed: {response.status_code}")
        except Exception as e:
            print(f"✗ Analysis for {water_type} error: {e}")

def test_water_types_endpoint():
    """Test water types endpoint"""
    print("\nTesting water types endpoint...")
    
    try:
        response = requests.get(f"{BASE_URL}/api/water-types")
        if response.status_code == 200:
            water_types = response.json()
            print("✓ GET /api/water-types successful")
            print(f"  Available water types: {list(water_types.keys())}")
        else:
            print(f"✗ GET /api/water-types failed: {response.status_code}")
    except Exception as e:
        print(f"✗ GET /api/water-types error: {e}")

def test_main_page():
    """Test main page accessibility"""
    print("\nTesting main page...")
    
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✓ Main page accessible")
            if "E-Tongue" in response.text:
                print("✓ Page contains expected content")
            else:
                print("✗ Page missing expected content")
        else:
            print(f"✗ Main page failed: {response.status_code}")
    except Exception as e:
        print(f"✗ Main page error: {e}")

def continuous_sensor_simulation():
    """Simulate continuous sensor data updates"""
    print("\nStarting continuous sensor simulation...")
    print("Press Ctrl+C to stop")
    
    try:
        while True:
            sensor_data = simulate_sensor_data()
            try:
                response = requests.post(
                    f"{BASE_URL}/api/sensor-data",
                    json=sensor_data,
                    headers={"Content-Type": "application/json"}
                )
                if response.status_code == 200:
                    print(f"✓ Sensor data sent: T={sensor_data['temperature']}°C, "
                          f"H={sensor_data['humidity']}%, TDS={sensor_data['tds']}ppm")
                else:
                    print(f"✗ Failed to send sensor data: {response.status_code}")
            except Exception as e:
                print(f"✗ Error sending sensor data: {e}")
            
            time.sleep(2)  # Send data every 2 seconds
            
    except KeyboardInterrupt:
        print("\nStopping sensor simulation...")

def main():
    """Main test function"""
    print("E-Tongue System Test Suite")
    print("=" * 40)
    
    # Test all endpoints
    test_main_page()
    test_sensor_data_endpoint()
    test_water_analysis()
    test_water_types_endpoint()
    
    # Ask user if they want to run continuous simulation
    print("\n" + "=" * 40)
    choice = input("Run continuous sensor simulation? (y/n): ").lower()
    if choice == 'y':
        continuous_sensor_simulation()
    
    print("\nTest suite completed!")

if __name__ == "__main__":
    main()
