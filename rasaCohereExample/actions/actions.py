
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import cohere
import os
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("COHERE_API_KEY")
cohere_client = cohere.Client(API_KEY)

class ActionGenerateText(Action):

    def name(self) -> Text:
        return "action_generate_text"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        try:
            user_input = tracker.latest_message.get('text')
        except Exception as e:
            dispatcher.utter_message(text=f"An error occured : {str(e)}")
            return []
        
        try:
            response = cohere_client.chat(
                message=f"Generate a creative text about : {user_input}",
                max_tokens=100

            )
        except Exception as e:
            dispatcher.utter_message(text=f"An error occured : {str(e)}")
            return []

        generated_text = response.text

        dispatcher.utter_message(text=generated_text)
        return []





class ActionSummarizeText(Action):

    def name(self) -> Text:
        return "action_summarize_text"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:


        user_input = tracker.latest_message.get('text')

        try:
            # response = cohere_client.generate(
            #     model='command-light-nightly',
            #     prompt=f"Summarize this text : {user_input}",
            #     temperature=0.5

            # )
            response = cohere_client.summarize(
                text=user_input,
                length='medium',
                format='paragraph',
                model='summarize-xlarge',
                additional_command="Summarize this text :"
            )
            print(response)
            summary = response.summary_text
            print(summary)
            dispatcher.utter_message(text=summary)

        except Exception as e:
            dispatcher.utter_message(text=f"An error occured : {str(e)}")


        return []
