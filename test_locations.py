#!/usr/bin/env python3
"""
Test script for weather bot location functionality
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_location(location, description):
    """Test a specific location"""
    print(f"\n🧪 Testing: {description}")
    print(f"📍 Location: {location}")
    
    try:
        response = requests.get(f"{BASE_URL}/weather", params={"location": location})
        if response.status_code == 200:
            data = response.json()
            weather = data["data"]
            print(f"✅ Success: {weather['city']}, {weather['country']}")
            print(f"🌡️ Temperature: {weather['temperature']}°C")
            print(f"📍 Coordinates: {weather['coordinates']['lat']}, {weather['coordinates']['lon']}")
            print(f"🔍 Detected as: {weather['location_type']}")
        else:
            print(f"❌ Error: {response.status_code}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

def main():
    print("🌦️ Weather Bot Location Test")
    print("=" * 40)
    
    # Test different location types
    test_cases = [
        ("Tokyo", "City name"),
        ("10001", "US ZIP code"),
        ("SW1A 1AA", "UK postal code"),
        ("110001", "India PIN code"),
        ("K1A 0A6", "Canada postal code"),
        ("40.7128,-74.0060", "Coordinates (NYC)"),
        ("Mumbai", "Indian city"),
        ("London", "UK city")
    ]
    
    for location, description in test_cases:
        test_location(location, description)
    
    print("\n" + "=" * 40)
    print("🎯 Test completed!")

if __name__ == "__main__":
    main()