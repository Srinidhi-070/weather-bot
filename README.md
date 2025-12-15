# 🌦️ Weather Bot

<div align="center">

![Weather Bot](https://img.shields.io/badge/Weather-Bot-blue?style=for-the-badge&logo=weather&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

**A smart, beautiful weather application that provides precise weather information for any location worldwide**

[🚀 Quick Start](#-quick-start) • [📱 Features](#-features) • [🛠️ Installation](#️-installation) • [📡 API](#-api-endpoints)

</div>

---

## ✨ Features

🌍 **Global Coverage** - Get weather for any location worldwide  
📍 **Smart Location Detection** - Supports cities, PIN codes, ZIP codes, coordinates  
🎨 **Beautiful UI** - Clean, responsive Streamlit interface  
⚡ **Real-time Data** - Live weather from OpenWeatherMap API  
🔍 **Intelligent Search** - Automatically detects input format  
🏠 **Local Area Names** - Shows proper locality names (not landmarks)  

## 🌟 Supported Locations

| 🏙️ Format | 📝 Examples | 🌐 Coverage |
|-----------|-------------|-------------|
| **Indian Cities** | Mumbai, Delhi, Bangalore | 🇮🇳 All major cities |
| **Indian PIN Codes** | 560001, 400001, 110001 | 🏘️ Precise localities |
| **US ZIP Codes** | 10001, 90210, 60601 | 🇺🇸 All US locations |
| **UK Postal Codes** | SW1A 1AA, M1 1AA | 🇬🇧 UK postcodes |
| **Coordinates** | 12.9716,77.5946 | 🌍 Anywhere on Earth |

## 🚀 Quick Start

### 🎯 One-Click Setup

```bash
# Clone the repository
git clone https://github.com/Srinidhi-070/weather-bot.git
cd weather-bot

# Install dependencies
pip install -r requirements.txt

# Run the application
start.bat  # Windows
# or python run_backend.py & streamlit run ui/app.py  # Linux/Mac
```

### 🌐 Access the App
- **🖥️ Web Interface**: http://localhost:8501
- **🔗 API Docs**: http://localhost:8000/docs

## 🛠️ Installation

### Prerequisites
- 🐍 Python 3.8+
- 🔑 OpenWeatherMap API key ([Get free key](https://openweathermap.org/api))

### Setup Steps

1. **📥 Clone Repository**
   ```bash
   git clone https://github.com/Srinidhi-070/weather-bot.git
   cd weather-bot
   ```

2. **📦 Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **⚙️ Configure Environment**
   ```bash
   # Edit .env file
   WEATHER_API_KEY=your_openweathermap_api_key
   DEBUG=true
   UNITS=metric
   ```

4. **🚀 Launch Application**
   ```bash
   # Windows
   start.bat
   
   # Manual start
   cd backend && uvicorn main:app --reload --port 8000
   streamlit run ui/app.py
   ```

## 📡 API Endpoints

### 🌤️ Current Weather
```http
GET /weather?location={location}
```

**📍 Example Requests:**
```bash
# Indian city
curl "http://localhost:8000/weather?location=Mumbai"

# PIN code (shows local area)
curl "http://localhost:8000/weather?location=560001"

# US ZIP code
curl "http://localhost:8000/weather?location=10001"

# Coordinates
curl "http://localhost:8000/weather?location=12.9716,77.5946"
```

### 📊 Weather Forecast
```http
GET /forecast?location={location}&days={1-5}
```

### ❤️ Health Check
```http
GET /health
```

## 🏗️ Architecture

```
🌦️ weather-bot/
├── 🔧 backend/
│   ├── config.py          # ⚙️ Configuration
│   ├── main.py            # 🚀 FastAPI app
│   └── weather_service.py # 🌍 Weather logic
├── 🎨 ui/
│   └── app.py            # 🖥️ Streamlit UI
├── 📋 requirements.txt    # 📦 Dependencies
├── 🔐 .env               # 🔑 Environment
├── 🚀 start.bat          # ▶️ Quick start
└── 📖 README.md          # 📚 Documentation
```

## 🎯 Smart Features

### 🧠 Intelligent Location Detection
- **🏙️ Cities**: Mumbai, Tokyo, London
- **📮 PIN Codes**: 560001 → Bangalore G.P.O.
- **📫 ZIP Codes**: 10001 → New York
- **🗺️ Coordinates**: Auto-detected format

### 🏠 Local Area Resolution
- ✅ Shows **Yelahanka** instead of "Legislative Home"
- ✅ Displays **Bangalore G.P.O.** for 560001
- ✅ Avoids landmark/government building names
- ✅ Uses proper locality/division names

## 🎨 Screenshots

### 🖥️ Main Interface
```
🌦️ Weather Bot
Get weather for any location worldwide

💡 Examples: Mumbai • Delhi • 560001 (Bangalore) • 10001 (US)

┌─────────────────────────────────────┐
│ Enter location: [Mumbai________]    │
└─────────────────────────────────────┘

        🚀 Get Weather
```

### 📊 Weather Display
```
        ☀️
   Mumbai, IN
     28°C
   Clear Sky

💧 65%  🌬️ 12 km/h  🌡️ Feels 31°C
```

## 🔧 Configuration

### 🌍 Environment Variables
```env
# 🔑 Required
WEATHER_API_KEY=your_openweathermap_key

# ⚙️ Optional
DEBUG=true
UNITS=metric          # metric, imperial, kelvin
API_TIMEOUT=10        # seconds
CACHE_TTL=300        # cache duration
HOST=127.0.0.1       # server host
PORT=8000            # server port
```

## 🧪 Testing

```bash
# Test different location formats
python test_locations.py

# Test API endpoints
curl "http://localhost:8000/health"
curl "http://localhost:8000/weather?location=Mumbai"
```

## 🤝 Contributing

1. 🍴 Fork the repository
2. 🌿 Create feature branch (`git checkout -b feature/amazing-feature`)
3. 💾 Commit changes (`git commit -m 'Add amazing feature'`)
4. 📤 Push to branch (`git push origin feature/amazing-feature`)
5. 🔄 Open Pull Request

## 📄 License

📜 This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- 🌍 [OpenWeatherMap](https://openweathermap.org/) for weather data
- 📮 [India Post API](https://api.postalpincode.in/) for PIN code resolution
- 🚀 [FastAPI](https://fastapi.tiangolo.com/) for the backend framework
- 🎨 [Streamlit](https://streamlit.io/) for the beautiful UI

---

<div align="center">

**Made with ❤️ for accurate weather information**

⭐ Star this repo if you found it helpful!

</div>