# NASA Weather Probability API

A backend service that provides historical weather condition probabilities using NASA Earth observation data.

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the server:
```bash
python main.py
```

3. Test the API:
```bash
python test_api.py
```

## API Endpoints

### GET /weather/query
Query weather probabilities for a location and date.

**Parameters:**
- `latitude` (float, required): Latitude coordinate
- `longitude` (float, required): Longitude coordinate  
- `month` (int, required): Target month (1-12)
- `day` (int, required): Target day (1-31)
- `start_year` (int, optional): Data start year (default: 2015)
- `end_year` (int, optional): Data end year (default: 2024)
- `location_name` (string, optional): Display name for location

**Example:**
GET /weather/query?
latitude=40.7128&longitude=-74.0060&month=7&day=15&location_name=New%20York


### GET /weather/export
Export weather data in CSV or JSON format.

**Parameters:**
- `latitude` (float, required): Latitude coordinate
- `longitude` (float, required): Longitude coordinate
- `format` (string, optional): Export format - 'csv' or 'json' (default: 'csv')
- `start_year` (int, optional): Data start year (default: 2015)
- `end_year` (int, optional): Data end year (default: 2024)

### GET /weather/thresholds
Get current weather condition thresholds and units.

### GET /weather/health
Health check endpoint.

## Weather Condition Thresholds

- **Very Hot**: Temperature > 35°C
- **Very Cold**: Temperature < 10°C  
- **Very Wet**: Precipitation > 10mm/day
- **Very Windy**: Wind speed > 10 m/s
- **Very Uncomfortable**: (Temperature > 30°C AND Humidity > 70%) OR Very Windy

## Data Source

This API uses NASA's POWER (Prediction of Worldwide Energy Resources) API for historical weather data from 2015-2024.

## Team Roles

- **Data Specialist (Ali Faisal)**: NASA data research and preprocessing
- **Backend Developer (Abdulrahman)**: API development and data processing
- **Frontend Developer (Ahmed Khalil)**: Dashboard and visualization
- **User Experience**: Interface design and user flow

## Usage Example

```python
import requests

# Query weather probabilities
response = requests.get('http://localhost:5000/weather/query', params={
    'latitude': 40.7128,
    'longitude': -74.0060,
    'month': 7,
    'day': 15,
    'location_name': 'New York'
})

data = response.json()
print(f"Very hot probability: {data['results']['daily_probabilities']['very_hot']}%")
```

## Response Format

The API returns comprehensive weather data including:
- Daily probabilities for each weather condition
- Monthly probability trends
- Basic weather statistics
- Human-readable summary text
- Data period information
- Metadata about thresholds and data sources
