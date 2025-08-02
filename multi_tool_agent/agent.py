import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_weather_indonesia(city: str) -> dict:
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return {
            "status": "error",
            "error_message": "API Key tidak ditemukan. Cek file .env kamu."
        }

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city},ID&appid=8f8341888b328d37201663fdc9dd4f2d&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        suhu = data["main"]["temp"]
        deskripsi = data["weather"][0]["description"]
        return {
            "status": "success",
            "report": f"Cuaca di {city.title()} saat ini {deskripsi} dengan suhu {suhu}°C."
        }
    else:
        return {
            "status": "error",
            "error_message": f"Tidak dapat menemukan data cuaca untuk kota '{city}'."
        }
