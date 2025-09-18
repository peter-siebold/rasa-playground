
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import psycopg2

class ActionHelloWorld(Action):

    def name(self) -> Text:
        return "action_save_data"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        name = tracker.get_slot("name")
        email = tracker.get_slot("email")
        try:
            conn = psycopg2.connect("dbname=rasa user=postgres password=postgres host=localhost port=5432")
            cur = conn.cursor()
            cur.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))

            conn.commit()
            cur.close()
            conn.close()
        except Exception as e:
            dispatcher.utter_message(text=f"An error occurred: {e}")
            return []

        dispatcher.utter_message(response="utter_thanks")
        return []
