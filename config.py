# Configuration file for E-Tongue system

# Flask server configuration
FLASK_HOST = "0.0.0.0"
FLASK_PORT = 5000
DEBUG_MODE = True

# Sensor calibration values
TDS_CALIBRATION = {
    "min_raw": 0,
    "max_raw": 4095,
    "min_ppm": 0,
    "max_ppm": 1000
}

GAS_CALIBRATION = {
    "min_raw": 0,
    "max_raw": 4095,
    "min_ppm": 0,
    "max_ppm": 2000
}

# Water type characteristics
WATER_CHARACTERISTICS = {
    "neem": {
        "name": "Neem Water",
        "color": "#228B22",
        "ph_range": (6.5, 7.5),
        "tds_range": (100, 200),
        "gas_range": (150, 300)
    },
    "tulasi": {
        "name": "Tulasi Water", 
        "color": "#32CD32",
        "ph_range": (6.0, 7.0),
        "tds_range": (80, 150),
        "gas_range": (100, 250)
    },
    "gandham": {
        "name": "Gandham Water",
        "color": "#8B4513", 
        "ph_range": (5.5, 6.5),
        "tds_range": (120, 180),
        "gas_range": (200, 400)
    },
    "tamarind": {
        "name": "Tamarind Water",
        "color": "#A0522D",
        "ph_range": (2.0, 3.0),
        "tds_range": (300, 500),
        "gas_range": (200, 400)
    },
    "turmeric": {
        "name": "Turmeric Water",
        "color": "#FFD700",
        "ph_range": (6.0, 7.0),
        "tds_range": (150, 250),
        "gas_range": (100, 250)
    },
    "mint": {
        "name": "Mint Water",
        "color": "#90EE90",
        "ph_range": (6.5, 7.5),
        "tds_range": (90, 140),
        "gas_range": (80, 200)
    }
}

# Quality thresholds
QUALITY_THRESHOLDS = {
    "excellent": 80,
    "good": 60,
    "fair": 40,
    "poor": 20
}
