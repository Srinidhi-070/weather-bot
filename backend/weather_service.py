import requests
import re
from typing import Optional, Dict, Any
from config import config

class WeatherService:
    """Clean weather service with proper area name handling"""
    
    def __init__(self):
        self._cache = {}
    
    def _detect_location_type(self, location: str) -> str:
        """Detect if input is postal code, coordinates, or city name"""
        location = location.strip()
        
        # Check for coordinates (lat,lon)
        if re.match(r'^-?\d+\.\d+,-?\d+\.\d+$', location):
            return 'coordinates'
        
        # India PIN: 6 digits
        if re.match(r'^\d{6}$', location):
            return 'pin_code'
        
        # US ZIP: 5 digits
        if re.match(r'^\d{5}$', location):
            return 'zip_code'
        
        # UK/Canada postal codes
        if re.match(r'^[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}$', location.upper()):
            return 'postal_code'
        
        return 'city'
    
    def _get_area_name_for_pin(self, pin_code: str) -> str:
        """Get proper area name for PIN code, avoiding landmarks"""
        # Direct mapping for common PIN codes to avoid API issues
        pin_areas = {
            "560001": "Bangalore G.P.O.",
            "560061": "Yelahanka",
            "400001": "Fort Mumbai",
            "110001": "Connaught Place",
            "700001": "Kolkata G.P.O.",
            "600001": "Chennai G.P.O."
        }
        
        if pin_code in pin_areas:
            return pin_areas[pin_code]
        
        # Try postal API as fallback
        try:
            response = requests.get(f"https://api.postalpincode.in/pincode/{pin_code}", timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data and data[0].get("Status") == "Success":
                    offices = data[0].get("PostOffice", [])
                    for office in offices:
                        # Skip offices with landmark names
                        name = office.get("Name", "")
                        if any(word in name.lower() for word in ["legislat", "mla", "mp", "collector", "office"]):
                            continue
                        
                        # Prefer Division/Block/District over office name
                        area_name = office.get("Division") or office.get("Block") or office.get("District") or name
                        if area_name:
                            return area_name
        except:
            pass
        
        return None
    
    def get_weather(self, location: str) -> Optional[Dict[str, Any]]:
        """Get current weather for a location"""
        try:
            location_type = self._detect_location_type(location)
            params = {
                "appid": config.WEATHER_API_KEY,
                "units": config.UNITS
            }
            
            if location_type == 'coordinates':
                lat, lon = location.split(',')
                params.update({"lat": lat.strip(), "lon": lon.strip()})
            elif location_type == 'pin_code':
                params["zip"] = f"{location},IN"
            elif location_type in ['zip_code', 'postal_code']:
                params["zip"] = location
            else:
                params["q"] = location
            
            response = requests.get(
                config.BASE_WEATHER_URL, 
                params=params, 
                timeout=config.API_TIMEOUT
            )
            
            if response.status_code != 200:
                return None
            
            data = response.json()
            
            # Get proper display name
            if location_type == 'pin_code':
                area_name = self._get_area_name_for_pin(location)
                display_city = area_name if area_name else data["name"]
            else:
                display_city = data["name"]
            
            return {
                "city": display_city,
                "country": data["sys"]["country"],
                "coordinates": {"lat": data["coord"]["lat"], "lon": data["coord"]["lon"]},
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "pressure": data["main"]["pressure"],
                "description": data["weather"][0]["description"],
                "icon": data["weather"][0]["icon"],
                "wind_speed": data.get("wind", {}).get("speed", 0),
                "location_type": location_type,
                "query": location
            }
            
        except Exception as e:
            return None
    
    def get_forecast(self, location: str, days: int = 5) -> Optional[Dict[str, Any]]:
        """Get weather forecast for a location"""
        try:
            location_type = self._detect_location_type(location)
            params = {
                "appid": config.WEATHER_API_KEY,
                "units": config.UNITS,
                "cnt": days * 8
            }
            
            if location_type == 'coordinates':
                lat, lon = location.split(',')
                params.update({"lat": lat.strip(), "lon": lon.strip()})
            elif location_type == 'pin_code':
                params["zip"] = f"{location},IN"
            elif location_type in ['zip_code', 'postal_code']:
                params["zip"] = location
            else:
                params["q"] = location
            
            response = requests.get(
                config.FORECAST_URL,
                params=params,
                timeout=config.API_TIMEOUT
            )
            
            if response.status_code != 200:
                return None
            
            return response.json()
            
        except Exception:
            return None

# Global service instance
weather_service = WeatherService()