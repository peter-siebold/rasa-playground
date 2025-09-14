
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher


class ActionRecommendMovies(Action):

    def name(self) -> Text:
        return "action_recommend_movies"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        genre = next(tracker.get_latest_entity_values("genre"), None)

        if genre:
            if genre.lower() == "comedy":
                recommendations = ["The Hangover", "Superbad", "Step Brothers"]
            elif genre.lower() == "action":
                recommendations = ["Mad Max: Fury Road", "John Wick", "Die Hard"]
            elif genre.lower() == "drama":
                recommendations = ["The Shawshank Redemption", "Forrest Gump", "The Godfather"]
            else:
                recommendations = []

            if recommendations:
                recommendation_text = "Here are some {} movies you might like: {}".format(
                    genre, ", ".join(recommendations))
                dispatcher.utter_message(text=recommendation_text)
            else:
                dispatcher.utter_message(text="Sorry, I don't have recommendations for that genre.")

        else:
            dispatcher.utter_message(text="Please specify a genre to get movie recommendations.")

        return []
