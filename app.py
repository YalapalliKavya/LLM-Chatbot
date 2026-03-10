from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    payload = {
        "model": MODEL_NAME,
        "prompt": user_message,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    reply = response.json()["response"]

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
