from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

TOKEN = "eyJhbGciOiJIUzUxMiJ9.eyJzYWx0IjoiMmJjNmJjOGUtYmNkYi00MDU2LWFiNWItZTJiNzMwZGI1MTMyIiwiaWQiOiIyOTQwIn0.2uvAQgTQQt3ISoUJecy0XxbUhFeMr6kkKXZypKllCEy8oLvVn6BGkIEcskTLMhZeKxwDm3bBdWZVX2hTJzszYw"

def send_message(user_id, text):
    url = f"https://bot.sapp.ir/v1/{TOKEN}/sendMessage"
    data = {
        "chat_id": user_id,
        "text": text
    }
    requests.post(url, json=data)

@app.route('/', methods=['POST'])
def webhook():
    data = request.json

    try:
        message = data['message']['text']
        user_id = data['message']['from']['id']

        if message == "سلام":
            send_message(user_id, "سلام 👋 خوش اومدی")
        else:
            send_message(userپیامت رسید ✅")

    except:
        pass

    return jsonify({"status": "ok"})
