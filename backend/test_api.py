import requests
import json

# Test the API endpoints
base_url = "http://localhost:5000"

def test_health():
    """Test the health check endpoint"""
    try:
        response = requests.get(f"{base_url}/weather/health")
        print("Health Check:", response.json())
        return response.status_code == 200
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def test_query():
    """Test the weather query endpoint"""
    try:
        params = {
            'latitude': 40.7128,
            'longitude': -74.0060,
            'month': 7,
            'day': 15,
            'location_name': 'New York'
        }
        response = requests.get(f"{base_url}/weather/query", params=params)
        print("Query Result:")
        print(json.dumps(response.json(), indent=2))
        return response.status_code == 200
    except Exception as e:
        print(f"Query test failed: {e}")
        return False

def test_thresholds():
    """Test the thresholds endpoint"""
    try:
        response = requests.get(f"{base_url}/weather/thresholds")
        print("Thresholds:", response.json())
        return response.status_code == 200
    except Exception as e:
        print(f"Thresholds test failed: {e}")
        return False

def test_export():
    """Test the export endpoint"""
    try:
        params = {
            'latitude': 40.7128,
            'longitude': -74.0060,
            'format': 'json',
            'location_name': 'New York'
        }
        response = requests.get(f"{base_url}/weather/export", params=params)
        print(f"Export test: Status {response.status_code}")
        return response.status_code == 200
    except Exception as e:
        print(f"Export test failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing NASA Weather API...")
    print("=" * 50)
    
    tests = [
        ("Health Check", test_health),
        ("Thresholds", test_thresholds),
        ("Weather Query", test_query),
        ("Data Export", test_export)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        print("-" * 20)
        success = test_func()
        results.append((test_name, success))
        print()
    
    print("=" * 50)
    print("Test Results Summary:")
    for test_name, success in results:
        status = "PASS" if success else "FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(success for _, success in results)
    print(f"\nOverall: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")