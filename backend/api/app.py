from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import sys
from datetime import datetime, timedelta
import json
from typing import Dict, Any

# Add the parent directory to the path to import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_processing.weather_processor import WeatherDataProcessor

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize the weather processor
weather_processor = WeatherDataProcessor()

@app.route('/')
def home():
    """API home endpoint with basic information"""
    return jsonify({
        'message': 'NASA Weather Probability API',
        'version': '1.0.0',
        'endpoints': {
            'GET /weather/query': 'Query weather probabilities for a location and date',
            'GET /weather/export': 'Export weather data in CSV or JSON format',
            'GET /weather/health': 'Health check endpoint'
        }
    })

@app.route('/weather/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'weather-probability-api'
    })

@app.route('/weather/query', methods=['GET', 'POST'])
def query_weather():
    """
    Query weather probabilities for a specific location and date
    
    Parameters:
    - latitude: float (required)
    - longitude: float (required) 
    - month: int (1-12, required)
    - day: int (1-31, required)
    - start_year: int (optional, default: 2015)
    - end_year: int (optional, default: 2024)
    - location_name: str (optional, for display purposes)
    """
    
    try:
        # Get parameters from request
        if request.method == 'POST':
            data = request.get_json()
        else:
            data = request.args
        
        # Validate required parameters
        required_params = ['latitude', 'longitude', 'month', 'day']
        for param in required_params:
            if param not in data:
                return jsonify({
                    'error': f'Missing required parameter: {param}'
                }), 400
        
        # Parse and validate parameters
        try:
            latitude = float(data['latitude'])
            longitude = float(data['longitude'])
            month = int(data['month'])
            day = int(data['day'])
            start_year = int(data.get('start_year', 2015))
            end_year = int(data.get('end_year', 2024))
            location_name = data.get('location_name', f'Location {latitude}, {longitude}')
        except (ValueError, TypeError) as e:
            return jsonify({
                'error': f'Invalid parameter format: {str(e)}'
            }), 400
        
        # Validate ranges
        if not (-90 <= latitude <= 90):
            return jsonify({'error': 'Latitude must be between -90 and 90'}), 400
        if not (-180 <= longitude <= 180):
            return jsonify({'error': 'Longitude must be between -180 and 180'}), 400
        if not (1 <= month <= 12):
            return jsonify({'error': 'Month must be between 1 and 12'}), 400
        if not (1 <= day <= 31):
            return jsonify({'error': 'Day must be between 1 and 31'}), 400
        
        # Format dates for API
        start_date = f"{start_year}0101"
        end_date = f"{end_year}1231"
        
        # Fetch and process weather data
        print(f"Fetching weather data for {location_name} ({latitude}, {longitude})")
        df = weather_processor.fetch_weather_data(latitude, longitude, start_date, end_date)
        
        # Calculate weather conditions
        df = weather_processor.calculate_weather_conditions(df)
        
        # Get comprehensive weather summary
        weather_summary = weather_processor.get_weather_summary(df, month, day)
        
        # Add metadata
        response_data = {
            'query_info': {
                'location_name': location_name,
                'latitude': latitude,
                'longitude': longitude,
                'target_date': {
                    'month': month,
                    'day': day,
                    'month_name': datetime(2024, month, 1).strftime('%B')
                },
                'data_period': weather_summary['data_period']
            },
            'results': weather_summary,
            'metadata': {
                'api_version': '1.0.0',
                'generated_at': datetime.now().isoformat(),
                'data_source': 'NASA POWER API',
                'thresholds': weather_processor.thresholds
            }
        }
        
        return jsonify(response_data)
        
    except Exception as e:
        print(f"Error in query_weather: {str(e)}")
        return jsonify({
            'error': f'Internal server error: {str(e)}'
        }), 500

@app.route('/weather/export', methods=['GET', 'POST'])
def export_weather_data():
    """
    Export weather data for a location in CSV or JSON format
    
    Parameters:
    - latitude: float (required)
    - longitude: float (required)
    - format: str (csv or json, default: csv)
    - start_year: int (optional, default: 2015)
    - end_year: int (optional, default: 2024)
    - location_name: str (optional)
    """
    
    try:
        # Get parameters
        if request.method == 'POST':
            data = request.get_json()
        else:
            data = request.args
        
        # Validate required parameters
        if 'latitude' not in data or 'longitude' not in data:
            return jsonify({
                'error': 'Missing required parameters: latitude and longitude'
            }), 400
        
        # Parse parameters
        latitude = float(data['latitude'])
        longitude = float(data['longitude'])
        export_format = data.get('format', 'csv').lower()
        start_year = int(data.get('start_year', 2015))
        end_year = int(data.get('end_year', 2024))
        location_name = data.get('location_name', f'Location_{latitude}_{longitude}')
        
        # Validate format
        if export_format not in ['csv', 'json']:
            return jsonify({
                'error': 'Format must be csv or json'
            }), 400
        
        # Fetch and process data
        start_date = f"{start_year}0101"
        end_date = f"{end_year}1231"
        
        df = weather_processor.fetch_weather_data(latitude, longitude, start_date, end_date)
        df = weather_processor.calculate_weather_conditions(df)
        
        # Export data
        filepath = weather_processor.export_data(df, location_name, latitude, longitude, export_format)
        
        # Return file
        return send_file(
            filepath,
            as_attachment=True,
            download_name=f"{location_name}_weather_data.{export_format}",
            mimetype='text/csv' if export_format == 'csv' else 'application/json'
        )
        
    except Exception as e:
        print(f"Error in export_weather_data: {str(e)}")
        return jsonify({
            'error': f'Internal server error: {str(e)}'
        }), 500

@app.route('/weather/thresholds', methods=['GET'])
def get_thresholds():
    """Get current weather condition thresholds"""
    return jsonify({
        'thresholds': weather_processor.thresholds,
        'units': {
            'temperature': 'Celsius',
            'precipitation': 'mm/day',
            'wind_speed': 'm/s',
            'humidity': 'percentage'
        }
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Create data cache directory
    os.makedirs('data_cache', exist_ok=True)
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)