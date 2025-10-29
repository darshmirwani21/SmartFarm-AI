import requests
import json
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta
from config import Config

class WeatherService:
    def __init__(self):
        self.config = Config()
        self.api_key = self.config.WEATHER_API_KEY
        self.base_url = "http://api.openweathermap.org/data/2.5"
    
    def get_current_weather(self, lat: float, lon: float) -> Dict[str, Any]:
        """Get current weather conditions"""
        if not self.api_key:
            return self._get_mock_weather_data()
        
        try:
            url = f"{self.base_url}/weather"
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": "imperial"
            }
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            return self._format_weather_data(data)
        except Exception as e:
            print(f"Weather API error: {str(e)}")
            return self._get_mock_weather_data()
    
    def get_forecast(self, lat: float, lon: float, days: int = 5) -> Dict[str, Any]:
        """Get weather forecast for specified number of days"""
        if not self.api_key:
            return self._get_mock_forecast_data()
        
        try:
            url = f"{self.base_url}/forecast"
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": "imperial"
            }
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            return self._format_forecast_data(data, days)
        except Exception as e:
            print(f"Weather forecast API error: {str(e)}")
            return self._get_mock_forecast_data()
    
    def get_agricultural_weather_advice(self, lat: float, lon: float) -> Dict[str, Any]:
        """Get weather-based agricultural advice"""
        current = self.get_current_weather(lat, lon)
        forecast = self.get_forecast(lat, lon, 7)
        
        advice = {
            "current_conditions": current,
            "forecast": forecast,
            "agricultural_advice": self._generate_agricultural_advice(current, forecast)
        }
        
        return advice
    
    def _format_weather_data(self, data: Dict) -> Dict[str, Any]:
        """Format weather API response"""
        return {
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "description": data["weather"][0]["description"],
            "wind_speed": data["wind"]["speed"],
            "wind_direction": data["wind"].get("deg", 0),
            "visibility": data.get("visibility", 0),
            "uv_index": data.get("uvi", 0),
            "timestamp": datetime.now().isoformat()
        }
    
    def _format_forecast_data(self, data: Dict, days: int) -> Dict[str, Any]:
        """Format forecast API response"""
        forecast_items = []
        for item in data["list"][:days * 8]:  # 8 items per day (3-hour intervals)
            forecast_items.append({
                "datetime": item["dt_txt"],
                "temperature": item["main"]["temp"],
                "humidity": item["main"]["humidity"],
                "description": item["weather"][0]["description"],
                "precipitation": item.get("rain", {}).get("3h", 0),
                "wind_speed": item["wind"]["speed"]
            })
        
        return {
            "forecast": forecast_items,
            "location": data["city"]["name"],
            "country": data["city"]["country"]
        }
    
    def _generate_agricultural_advice(self, current: Dict, forecast: Dict) -> List[str]:
        """Generate agricultural advice based on weather conditions"""
        advice = []
        
        # Temperature advice
        temp = current["temperature"]
        if temp < 32:
            advice.append("⚠️ FROST WARNING: Protect sensitive crops with row covers or move indoors")
        elif temp < 50:
            advice.append("🌡️ Cold weather: Consider delaying planting of warm-season crops")
        elif temp > 90:
            advice.append("🌡️ Hot weather: Increase watering frequency and provide shade for sensitive plants")
        
        # Humidity advice
        humidity = current["humidity"]
        if humidity > 80:
            advice.append("💧 High humidity: Watch for fungal diseases, improve air circulation")
        elif humidity < 30:
            advice.append("🌵 Low humidity: Increase watering and consider mulching to retain moisture")
        
        # Wind advice
        wind_speed = current["wind_speed"]
        if wind_speed > 20:
            advice.append("💨 High winds: Secure row covers and check for plant damage")
        
        # Precipitation advice
        if "rain" in current["description"].lower():
            advice.append("🌧️ Rainy conditions: Avoid working in wet fields to prevent soil compaction")
        
        # UV Index advice
        uv_index = current.get("uv_index", 0)
        if uv_index > 7:
            advice.append("☀️ High UV: Protect yourself with sunscreen and consider shade for sensitive crops")
        
        # Forecast-based advice
        if forecast.get("forecast"):
            upcoming_rain = any("rain" in item["description"].lower() for item in forecast["forecast"][:3])
            if upcoming_rain:
                advice.append("🌧️ Rain forecast: Consider delaying field work and prepare for wet conditions")
            
            upcoming_frost = any(item["temperature"] < 32 for item in forecast["forecast"][:3])
            if upcoming_frost:
                advice.append("❄️ Frost forecast: Protect sensitive plants and consider harvesting tender crops")
        
        return advice
    
    def _get_mock_weather_data(self) -> Dict[str, Any]:
        """Return mock weather data when API is not available"""
        return {
            "temperature": 72,
            "feels_like": 75,
            "humidity": 65,
            "pressure": 1013,
            "description": "partly cloudy",
            "wind_speed": 8,
            "wind_direction": 180,
            "visibility": 10,
            "uv_index": 6,
            "timestamp": datetime.now().isoformat(),
            "note": "Mock data - API key not configured"
        }
    
    def _get_mock_forecast_data(self) -> Dict[str, Any]:
        """Return mock forecast data when API is not available"""
        forecast_items = []
        base_time = datetime.now()
        
        for i in range(40):  # 5 days * 8 intervals
            forecast_items.append({
                "datetime": (base_time + timedelta(hours=i*3)).strftime("%Y-%m-%d %H:%M:%S"),
                "temperature": 70 + (i % 10) - 5,
                "humidity": 60 + (i % 20),
                "description": ["sunny", "partly cloudy", "cloudy", "light rain"][i % 4],
                "precipitation": 0 if i % 4 != 3 else 0.1,
                "wind_speed": 5 + (i % 10)
            })
        
        return {
            "forecast": forecast_items,
            "location": "Sample Farm",
            "country": "US",
            "note": "Mock data - API key not configured"
        }
