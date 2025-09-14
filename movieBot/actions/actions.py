
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

import requests
import json
import os


class ActionRecommendMovies(Action):

    def name(self) -> Text:
        return "action_recommend_movies"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        genre = next(tracker.get_latest_entity_values("genre"), None)

        if not genre:
            dispatcher.utter_message(text="Please specify a genre to get movie recommendations.")
            return []
        
        api_key = os.getenv("MOVIE_API_KEY")
        if not api_key:
            dispatcher.utter_message(text="API key for movie service is not set.")
            return []
        
        genre_id = self.get_genre_id(genre, api_key)
        if not genre_id:
            dispatcher.utter_message(text="Sorry, I couldn't find that genre.")
            return []
 
        api_url = f"https://api.themoviedb.org/3/discover/movie?api_key={api_key}&with_genres={genre_id}"

        response = requests.get(api_url)
        if response.status_code == 200:
            data = response.json()
            movies = data.get("results", [])[:5]
            if movies:
                movie_titles = [movie["title"] for movie in movies]
                recommendation_text = "Here are some {} movies you might like: {}".format(
                    genre, ", ".join(movie_titles))
                dispatcher.utter_message(text=recommendation_text)
            else:
                dispatcher.utter_message(text="Sorry, I couldn't find any movies for that genre.")
        else:
            dispatcher.utter_message(text="Sorry, there was an error fetching movie recommendations.")

        return []

    def get_genre_id(self, genre, api_key):
        genre_api_url = f"https://api.themoviedb.org/3/genre/movie/list?api_key={api_key}"
        response = requests.get(genre_api_url)
        if response.status_code == 200:
            data = response.json()
            genres = data.get("genres", [])
            for g in genres:
                if g["name"].lower() == genre.lower():
                    return g["id"]
        return None

# class ActionRecommendMovies(Action):

#     def name(self) -> Text:
#         return "action_recommend_movies"

#     def run(self, dispatcher: CollectingDispatcher,
#             tracker: Tracker,
#             domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
#         genre = next(tracker.get_latest_entity_values("genre"), None)

#         if genre:
#             if genre.lower() == "comedy":
#                 recommendations = ["The Hangover", "Superbad", "Step Brothers"]
#             elif genre.lower() == "action":
#                 recommendations = ["Mad Max: Fury Road", "John Wick", "Die Hard"]
#             elif genre.lower() == "drama":
#                 recommendations = ["The Shawshank Redemption", "Forrest Gump", "The Godfather"]
#             else:
#                 recommendations = []

#             if recommendations:
#                 recommendation_text = "Here are some {} movies you might like: {}".format(
#                     genre, ", ".join(recommendations))
#                 dispatcher.utter_message(text=recommendation_text)
#             else:
#                 dispatcher.utter_message(text="Sorry, I don't have recommendations for that genre.")

#         else:
#             dispatcher.utter_message(text="Please specify a genre to get movie recommendations.")

#         return []
