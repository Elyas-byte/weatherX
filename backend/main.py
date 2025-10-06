# Main entry point for the Weather App Backend
from api.app import app

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)