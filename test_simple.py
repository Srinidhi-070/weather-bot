#!/usr/bin/env python3
"""
Simple test to check if everything works
"""
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from config import config
    print(f"✅ Config loaded. API Key: {config.WEATHER_API_KEY[:10]}...")
    
    from weather_service import weather_service
    print("✅ Weather service loaded")
    
    # Test Indian PIN code
    result = weather_service.get_weather("110001")
    if result:
        print(f"✅ PIN code test: {result['city']}, {result['country']} - {result['temperature']}°C")
    else:
        print("❌ PIN code test failed")
        
except Exception as e:
    print(f"❌ Error: {e}")