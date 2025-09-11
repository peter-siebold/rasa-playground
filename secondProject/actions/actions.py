# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions

from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher


class ExtractFoodEntity(Action):

    def name(self) -> Text:
        return "action_extract_food_entity"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        food_entity = next(tracker.get_latest_entity_values("food"), None)
        if food_entity:
            dispatcher.utter_message(text=f"You mentioned the food: {food_entity}")
        else:
            dispatcher.utter_message(
                text="Sorry, could not get what food you mentioned"
            )
        return []
    
class OrderFoodAction(Action):

    def name(self) -> Text:
        return "action_order_food"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        dispatcher.utter_message(text="Sure, what food would you like to order?")
        return []


class ConfirmOrderAction(Action):

    def name(self) -> Text:
        return "action_confirm_order"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        food_entity = next(tracker.get_latest_entity_values("food"), None)
        if food_entity:
            dispatcher.utter_message(text=f"Your order for {food_entity} has been placed!")
        else:
            dispatcher.utter_message(
                text="Sorry, I couldn't find the food item to confirm your order."
            )
        return []