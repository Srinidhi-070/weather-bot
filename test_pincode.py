import requests

def test_pincode():
    """Test PIN code functionality"""
    pin_codes = [
        "110001",  # New Delhi
        "400001",  # Mumbai
        "560001",  # Bangalore
        "600001",  # Chennai
        "700001"   # Kolkata
    ]
    
    for pin in pin_codes:
        try:
            response = requests.get("http://127.0.0.1:8000/weather", params={"location": pin})
            if response.status_code == 200:
                data = response.json()["data"]
                print(f"PIN {pin}: {data['city']}, {data['country']} - {data['temperature']}°C")
            else:
                print(f"PIN {pin}: Error {response.status_code}")
        except Exception as e:
            print(f"PIN {pin}: Connection error - {e}")

if __name__ == "__main__":
    test_pincode()