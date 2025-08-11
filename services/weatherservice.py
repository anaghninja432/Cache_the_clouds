# import requests
# from config import Config

# def fetch_weather_data(location):
#     api_url = f"http://api.weatherapi.com/v1/current.json?key={Config.VISUAL_CROSSING_API_KEY}&q={location}"

#     response = requests.get(api_url)
#     if response.status_code == 200:
#         return response.json()
#     else:
#         return {"error": "Failed to fetch weather data"}
