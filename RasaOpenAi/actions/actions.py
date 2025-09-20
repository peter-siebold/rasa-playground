

from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from openai import OpenAI
import os
import json
from dotenv import load_dotenv
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

class ActionGenerateLLMResponse(Action):

    def name(self) -> Text:
        return "action_generate_llm_response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        try:
            if not openai_api_key:
                raise ValueError("OpenAI API key is not set. Please set the OPENAI_API_KEY environment variable.")
        except Exception as e:
            dispatcher.utter_message(text=f"Error: {str(e)}")
            return []
        
        try:
            user_message = tracker.latest_message.get('text')
            client = OpenAI(api_key=openai_api_key)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                temperature=0.2,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": user_message}
                ]
            )
            llm_response = response.choices[0].message.content
            dispatcher.utter_message(text=llm_response)
        except Exception as e:
            dispatcher.utter_message(text=f"Error: {str(e)}")
            

        return []
