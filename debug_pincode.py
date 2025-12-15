import requests
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from config import config

def test_api_directly():
    """Test OpenWeatherMap API directly with PIN codes"""
    pin_codes = ["110001", "400001", "560001"]
    
    for pin in pin_codes:
        print(f"\n🧪 Testing PIN: {pin}")
        
        # Test with country code
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "zip": f"{pin},IN",
            "appid": config.WEATHER_API_KEY,
            "units": "metric"
        }
        
        try:
            response = requests.get(url, params=params)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {data['name']}, {data['sys']['country']} - {data['main']['temp']}°C")
            else:
                print(f"❌ Error: {response.text}")
                
        except Exception as e:
            print(f"❌ Exception: {e}")

if __name__ == "__main__":
    test_api_directly()