import streamlit as st
import requests
import time
import random

BACKEND_URL = "http://127.0.0.1:8000/weather"

st.set_page_config(page_title="Weather Bot", layout="centered")

# Clean CSS
st.markdown("""
<style>
.main-title {
    font-size: 48px;
    text-align: center;
    margin-bottom: 10px;
}
.subtitle {
    text-align: center;
    color: #666;
    margin-bottom: 30px;
}
.weather-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 30px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin: 20px 0;
}
.location-info {
    background: #1683F2;
    padding: 20px;
    border-radius: 10px;
    margin: 15px 0;
    border-left: 4px solid #667eea;
}
</style>
""", unsafe_allow_html=True)

# Clean Header
st.markdown('<div class="main-title">🌦️ Weather Bot</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Get weather for any location worldwide</div>', unsafe_allow_html=True)

# Simple examples
st.info("💡 **Examples:** Mumbai • Delhi • 110001 (Delhi) • 400001 (Mumbai) • 560001 (Bangalore) • 10001 (US) • SW1A 1AA (UK)")

# Input
location = st.text_input(
    "Enter location:",
    placeholder="Mumbai, Delhi, 110001, 400001, 560001, etc.",
    label_visibility="collapsed"
)

if st.button("🚀 Get Weather", use_container_width=True, type="primary"):
    if not location.strip():
        st.warning("Please enter a location!")
    else:
        with st.spinner("Getting weather data..."):
            try:
                response = requests.get(BACKEND_URL, params={"location": location})
                data = response.json()
                
                if response.status_code == 200:
                    weather_data = data["data"]
                    temp = weather_data.get("temperature", "N/A")
                    desc = weather_data.get("description", "N/A")
                    humidity = weather_data.get("humidity", "N/A")
                    city_name = weather_data.get("city", "Unknown")
                    country = weather_data.get("country", "")
                    coords = weather_data.get("coordinates", {})
                    wind_speed = weather_data.get("wind_speed", 0)
                    feels_like = weather_data.get("feels_like", "N/A")
                    
                    # Weather emoji
                    if "clear" in desc.lower():
                        weather_emoji = "☀️"
                    elif "rain" in desc.lower():
                        weather_emoji = "🌧️"
                    elif "cloud" in desc.lower():
                        weather_emoji = "☁️"
                    elif "snow" in desc.lower():
                        weather_emoji = "❄️"
                    else:
                        weather_emoji = "🌤️"
                    
                    # Weather display
                    st.markdown(f"""
                    <div class="weather-card">
                        <div style="font-size: 80px; margin-bottom: 10px;">{weather_emoji}</div>
                        <h1 style="margin: 10px 0;">{city_name}, {country}</h1>
                        <h2 style="margin: 10px 0; font-size: 48px;">{temp}°C</h2>
                        <p style="font-size: 20px; margin: 15px 0;">{desc.title()}</p>
                        <div style="display: flex; justify-content: space-around; margin-top: 20px; font-size: 16px;">
                            <div>💧 {humidity}%</div>
                            <div>🌬️ {wind_speed} m/s</div>
                            <div>🌡️ Feels {feels_like}°C</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Location details
                    st.markdown(f"""
                    <div class="location-info">
                        <strong>📍 Location:</strong> {location}<br>
                        <strong>🗺️ Coordinates:</strong> {coords.get('lat', 'N/A')}, {coords.get('lon', 'N/A')}
                    </div>
                    """, unsafe_allow_html=True)
                    
                else:
                    st.error("Location not found. Please check your input.")
                    
            except Exception as e:
                st.error("Cannot connect to weather service. Please start the backend server.")

# Footer
st.markdown("---")
st.markdown("🌍 **Supports:** Indian Cities (Mumbai, Delhi, Bangalore) • Indian PIN Codes (110001, 400001, 560001) • Global locations")