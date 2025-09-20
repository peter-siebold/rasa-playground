from flask import Flask, render_template, request, jsonify
import requests


RASA_API_URL = 'http://localhost:5005/webhooks/rest/webhook'


app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')



@app.route('/webhook', methods =['POST'])
def webhook():
    user_message = request.json['message']
    print({user_message})


    try:
        rasa_response = requests.post(RASA_API_URL, json={'message':user_message})
        rasa_response_json = rasa_response.json()

        if rasa_response_json:
            bot_response = rasa_response_json[0]['text']
        else:
            bot_response = "Sorry, i did not understand that. "

        print({bot_response})
        return jsonify({'response':bot_response})


    except Exception as e:
        print(f"Error is : {e}")


if __name__ == "__main__":
    app.run(debug=True, port=3000)