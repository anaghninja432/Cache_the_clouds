from flask import Blueprint, request, render_template, jsonify
import requests
from config import Config
import os
from services.redis import RedisClient

weather_routes = Blueprint("weather", __name__,template_folder="../forms")
redis_client=RedisClient()

@weather_routes.route("/weather_form", methods=["GET", "POST"])
def weather_form():
    if request.method == "POST":
        location = request.form.get("location", "Bangalore")
        api_url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{location}?unitGroup=metric&key={Config.VISUAL_CROSSING_API_KEY}&contentType=json"
        cache_key=f"weather:{location.lower()}"

        cached_data=redis_client.get_weather_cache(cache_key)
        if cached_data:
            return jsonify({"source":"cache","data":cached_data})
        response = requests.get(api_url)
        
        if response.status_code == 200:
            weather_data = response.json()
            redis_client.set_weather_cache(cache_key,response.json(),Config.CACHE_EXPIRATION)
            return jsonify(weather_data)  # Display JSON result directly
        else:
            return jsonify({"error": "Could not fetch weather data. Please check the city name."})

    return render_template("weather_form.html")
