import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
import groq

# Load env vars from .env (if present)
load_dotenv()

app = Flask(__name__)

# -------------------------------clear
# Groq API Configuration
# -------------------------------
API_KEY = os.getenv("GROQ_API_KEY")
if not API_KEY:
    raise RuntimeError("Missing API key. Set GROQ_API_KEY in the environment or .env file.")

client = groq.Groq(api_key=API_KEY)
MODEL = "groq/compound-mini"

# -------------------------------
# Home Page
# -------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------
# Chat Endpoint
# -------------------------------
@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        if not data or "message" not in data:
            return jsonify({"error": "No message provided"}), 400

        user_message = data["message"].strip()

        if not user_message:
            return jsonify({"error": "Empty message"}), 400

        # Bhagavad Gita AI Prompt
        prompt = f"""
You are a spiritual teacher who explains answers using the Bhagavad Gita.

User Question:
{user_message}

Give the answer in this format:
    
Bhagavad Gita Verse:
Explanation:
Life Advice:
"""

        # Generate response
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
        )

        reply_text = ""
        try:
            reply_text = response.choices[0].message.content
        except Exception:
            reply_text = "Krishna remains silent. Please ask again."

        return jsonify({"reply": reply_text})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# -------------------------------
# Run Flask Server
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)