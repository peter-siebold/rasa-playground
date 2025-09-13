from typing import Any, Text, Dict, List
import os
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import requests
import json

class ActionGetWeather(Action):

    def name(self) -> Text:
        return "action_get_weather"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # city = tracker.latest_message["text"]
        # weather_data = self.get_weather(city)
        city_slot = next(tracker.get_latest_entity_values("city"), None)
        city = tracker.get_slot("city") or city_slot

        if city:
            weather_data = self.get_weather(city)
            if weather_data:
                response = f"The weather in {weather_data['name']} is {weather_data['main']['temp']}°C. with {weather_data['weather'][0]['description']}."
            else:
                response = f"Sorry, I couldn't fetch the weather for {city}."
        else:
            response = "Please provide a city to get the weather information."

        dispatcher.utter_message(text=response)

        return []

    @staticmethod
    def get_weather(city: Text) -> Dict[Text, Any]:
        # This is a placeholder for actual weather fetching logic.
        # In a real implementation, you would call a weather API here.
        API_KEY = os.getenv("OPENWEATHER_API_KEY", "your_api_key_here")

        base_url = "http://api.openweathermap.org/data/2.5/weather?"

        params = {
            'q': city,
            'appid': API_KEY,
            'units': 'metric'
        }

        try:
            response = requests.get(base_url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                return None
        except Exception as e:
            print(f"Error fetching weather data: {e}")
            return None
