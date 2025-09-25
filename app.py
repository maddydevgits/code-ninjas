from flask import Flask, render_template, request, jsonify
import json
import datetime
import os

app = Flask(__name__)

# Sample water types for demonstration
WATER_TYPES = {
    'neem': {'name': 'Neem Water', 'color': '#228B22', 'ph_range': (6.5, 7.5)},
    'tulasi': {'name': 'Tulasi Water', 'color': '#32CD32', 'ph_range': (6.0, 7.0)},
    'gandham': {'name': 'Gandham Water', 'color': '#8B4513', 'ph_range': (5.5, 6.5)},
    'tamarind': {'name': 'Tamarind Water', 'color': '#A0522D', 'ph_range': (2.0, 3.0)},
    'turmeric': {'name': 'Turmeric Water', 'color': '#FFD700', 'ph_range': (6.0, 7.0)},
    'mint': {'name': 'Mint Water', 'color': '#90EE90', 'ph_range': (6.5, 7.5)}
}

# Sample sensor data storage
sensor_data = {
    'temperature': 25.0,
    'humidity': 60.0,
    'tds': 150.0,
    'gas': 200.0,
    'color_r': 255,
    'color_g': 255,
    'color_b': 255,
    'ph': 7.0,
    'timestamp': datetime.datetime.now().isoformat()
}

@app.route('/')
def index():
    return render_template('index.html', water_types=WATER_TYPES)

@app.route('/api/sensor-data', methods=['GET', 'POST'])
def sensor_data_endpoint():
    global sensor_data
    
    if request.method == 'POST':
        data = request.get_json()
        if data:
            sensor_data.update(data)
            sensor_data['timestamp'] = datetime.datetime.now().isoformat()
            return jsonify({'status': 'success', 'data': sensor_data})
    
    return jsonify(sensor_data)

@app.route('/api/analyze-water', methods=['POST'])
def analyze_water():
    data = request.get_json()
    water_type = data.get('water_type', 'unknown')
    
    # Simulate analysis based on sensor readings
    analysis = {
        'water_type': water_type,
        'water_name': WATER_TYPES.get(water_type, {}).get('name', 'Unknown'),
        'temperature': sensor_data['temperature'],
        'humidity': sensor_data['humidity'],
        'tds': sensor_data['tds'],
        'gas_level': sensor_data['gas'],
        'color': {
            'r': sensor_data['color_r'],
            'g': sensor_data['color_g'],
            'b': sensor_data['color_b']
        },
        'ph': sensor_data['ph'],
        'quality_score': calculate_quality_score(sensor_data),
        'timestamp': datetime.datetime.now().isoformat()
    }
    
    return jsonify(analysis)

def calculate_quality_score(data):
    """Calculate a quality score based on sensor readings"""
    score = 100
    
    # Temperature factor (optimal around 20-25°C)
    temp = data['temperature']
    if temp < 15 or temp > 30:
        score -= 20
    elif temp < 18 or temp > 28:
        score -= 10
    
    # TDS factor (lower is better for drinking water)
    tds = data['tds']
    if tds > 500:
        score -= 30
    elif tds > 300:
        score -= 15
    
    # Gas factor (lower is better)
    gas = data['gas']
    if gas > 1000:
        score -= 25
    elif gas > 500:
        score -= 10
    
    # pH factor (closer to 7 is better)
    ph = data['ph']
    if ph < 4 or ph > 10:
        score -= 20
    elif ph < 5 or ph > 9:
        score -= 10
    
    return max(0, score)

@app.route('/api/water-types')
def get_water_types():
    return jsonify(WATER_TYPES)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=4005)
