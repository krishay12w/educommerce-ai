from flask import Blueprint, render_template, request, jsonify
import os
import openai

main = Blueprint('main', __name__)

openai.api_key = os.getenv("OPENAI_API_KEY")

@main.route("/")
def home():
    return render_template("index.html")

@main.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    prompt = data.get("prompt", "")
    if not prompt:
        return jsonify({"error": "No prompt provided"}), 400

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return jsonify({"response": response.choices[0].message.content})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
