# Configuration settings for the Weather App Backend

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Base configuration class"""
    
    # API Configuration
    API_VERSION = "1.0.0"
    API_TITLE = "NASA Weather Probability API"
    API_DESCRIPTION = "API for querying historical weather condition probabilities using NASA Earth observation data"
    
    # NASA POWER API Configuration
    NASA_POWER_BASE_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"
    NASA_POWER_VARIABLES = "T2M_MAX,T2M_MIN,PRECTOT,WS2M,RH2M"
    NASA_POWER_COMMUNITY = "RE"
    
    # Data Configuration
    DEFAULT_START_YEAR = 2015
    DEFAULT_END_YEAR = 2024
    CACHE_DIR = "data_cache"
    
    # Weather Condition Thresholds
    WEATHER_THRESHOLDS = {
        'very_hot': 35,      # Celsius
        'very_cold': 10,     # Celsius
        'very_wet': 10,      # mm/day
        'very_windy': 10,    # m/s
        'very_uncomfortable_temp': 30,  # Celsius
        'very_uncomfortable_humidity': 70  # %
    }
    
    # API Rate Limiting
    RATE_LIMIT_PER_MINUTE = 60
    RATE_LIMIT_PER_HOUR = 1000
    
    # Caching Configuration
    CACHE_TTL_HOURS = 24
    MAX_CACHE_SIZE_MB = 500
    
    # Export Configuration
    MAX_EXPORT_DAYS = 3650  # 10 years
    SUPPORTED_EXPORT_FORMATS = ['csv', 'json']
    
    # Error Handling
    MAX_RETRIES = 3
    REQUEST_TIMEOUT = 30
    
    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'weather_api.log')
    
    # Flask Configuration
    FLASK_HOST = os.getenv('FLASK_HOST', '0.0.0.0')
    FLASK_PORT = int(os.getenv('FLASK_PORT', 5000))
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    # CORS Configuration
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*').split(',')
    
    @staticmethod
    def get_thresholds_with_units():
        """Get thresholds with their units for API responses"""
        return {
            'very_hot': {'value': Config.WEATHER_THRESHOLDS['very_hot'], 'unit': 'Celsius'},
            'very_cold': {'value': Config.WEATHER_THRESHOLDS['very_cold'], 'unit': 'Celsius'},
            'very_wet': {'value': Config.WEATHER_THRESHOLDS['very_wet'], 'unit': 'mm/day'},
            'very_windy': {'value': Config.WEATHER_THRESHOLDS['very_windy'], 'unit': 'm/s'},
            'very_uncomfortable_temp': {'value': Config.WEATHER_THRESHOLDS['very_uncomfortable_temp'], 'unit': 'Celsius'},
            'very_uncomfortable_humidity': {'value': Config.WEATHER_THRESHOLDS['very_uncomfortable_humidity'], 'unit': 'percentage'}
        }

class DevelopmentConfig(Config):
    """Development configuration"""
    FLASK_DEBUG = True
    LOG_LEVEL = 'DEBUG'

class ProductionConfig(Config):
    """Production configuration"""
    FLASK_DEBUG = False
    LOG_LEVEL = 'WARNING'

class TestingConfig(Config):
    """Testing configuration"""
    FLASK_DEBUG = True
    LOG_LEVEL = 'DEBUG'
    CACHE_DIR = "test_cache"

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}