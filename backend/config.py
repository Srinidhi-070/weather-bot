import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration"""
    
    # Weather API - OpenWeatherMap
    WEATHER_API_KEY: str = os.getenv("WEATHER_API_KEY", "a9a4cb9bba205280d3c7f855a3b2f7ca")
    BASE_WEATHER_URL: str = "https://api.openweathermap.org/data/2.5/weather"
    FORECAST_URL: str = "https://api.openweathermap.org/data/2.5/forecast"
    
    # API Settings
    API_TIMEOUT: int = int(os.getenv("API_TIMEOUT", "10"))
    UNITS: str = os.getenv("UNITS", "metric")  # metric, imperial, kelvin
    
    # App Settings
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    HOST: str = os.getenv("HOST", "127.0.0.1")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # Cache Settings
    CACHE_TTL: int = int(os.getenv("CACHE_TTL", "300"))  # 5 minutes
    
    @classmethod
    def validate(cls) -> bool:
        """Validate required configuration"""
        if not cls.WEATHER_API_KEY:
            raise ValueError("WEATHER_API_KEY is required")
        return True

# Global config instance
config = Config()