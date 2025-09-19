
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker, FormValidationAction
from rasa_sdk.executor import CollectingDispatcher
from datetime import datetime
from rasa_sdk.types import DomainDict


class ActionSayInfo(Action):

    def name(self) -> Text:
        return "action_say_info"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        name = tracker.get_slot("name")
        date = tracker.get_slot("date")
        time = tracker.get_slot("time")

        if name and date and time:
            dispatcher.utter_message(text=f"Thanks, Mr. {name}. Your appointment date and time is {date} at {time}.")
        else:
            dispatcher.utter_message(text="I could not retrieve all information, Please check your inputs. ")




        return []

    class ActionSayInfo(Action):

        def name(self) -> Text:
            return "action_say_info"

        def run(self, dispatcher: CollectingDispatcher,
                tracker: Tracker,
                domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

            name = tracker.get_slot("name")
            date = tracker.get_slot("date")
            time = tracker.get_slot("time")

            if name and date and time:
                dispatcher.utter_message(
                    text=f"Thanks, Mr. {name}. Your appointment date and time is {date} at {time}.")
            else:
                dispatcher.utter_message(text="I could not retrieve all information, Please check your inputs. ")

            return []



class ActionProvideServicesInfo(Action):

    def name(self) -> Text:
        return "action_provide_services_info"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # Prepare the response with service information
        response_text = (
            "We offer a variety of services, including:\n"
            "- Appointment Booking\n"
            "- Service Information\n"
            "- Feedback Collection\n"
            "If you need details about a specific service, feel free to ask!"
        )

        dispatcher.utter_message(text=response_text)

        return []




class ValidateAppointmentForm(FormValidationAction):
    def name(self) -> str:
        return "validate_appointment_form"

    def validate_date(
        self,
        slot_value: str,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: DomainDict,
    ) -> dict:
        try:
            # Parse the date from the slot value
            appointment_date = datetime.strptime(slot_value, "%Y-%m-%d").date()
            # Check if the date is in the future
            if appointment_date < datetime.now().date():
                dispatcher.utter_message(text="It is the future date, Please provide the current date.")
                return {"date": None}
            # Valid date
            return {"date": slot_value}
        except ValueError:
            # Handle invalid date format
            dispatcher.utter_message(text="Please enter the date in YYYY-MM-DD format.")
            return {"date": None}
