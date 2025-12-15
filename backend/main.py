from fastapi import FastAPI, Query, HTTPException
from weather_service import weather_service
from config import config

# Validate configuration on startup
config.validate()

app = FastAPI(
    title="Weather Bot Backend",
    description="Weather bot API for real-time weather data",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Weather Bot API is running!"}

@app.get("/weather")
def get_weather_endpoint(location: str = Query(..., description="Location (city name, postal code, or coordinates)")):
    """Get current weather for a location"""
    result = weather_service.get_weather(location)
    
    if not result:
        raise HTTPException(status_code=404, detail="Location not found or API error")
    
    location_info = f"{result['city']}, {result['country']}"
    return {
        "message": f"It is currently {result['temperature']}°C in {location_info} with {result['description']}.",
        "data": result
    }

@app.get("/forecast")
def get_forecast_endpoint(
    location: str = Query(..., description="Location (city name, postal code, or coordinates)"),
    days: int = Query(3, description="Number of days (1-5)", ge=1, le=5)
):
    """Get weather forecast for a location"""
    result = weather_service.get_forecast(location, days)
    
    if not result:
        raise HTTPException(status_code=404, detail="Location not found or API error")
    
    return {
        "message": f"Weather forecast for {location} for the next {days} days",
        "data": result
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "api_key_configured": bool(config.WEATHER_API_KEY)}