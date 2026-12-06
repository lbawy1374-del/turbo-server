
from flask import Flask, request, jsonify
from groq import Groq
import os

app = Flask(__name__)

API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=API_KEY) if API_KEY else None

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "name": "TURBO AI",
        "status": "online",
        "message": "Turbo AI Server is running!"
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({"error": "API key is missing"}), 500

    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message is empty"}), 400

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are TURBO AI, a helpful assistant."},
                {"role": "user", "content": message}
            ]
        )

        return jsonify({
            "reply": response.choices[0].message.content
        })

    except Exception:
        return jsonify({"error": "AI service unavailable"}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
