from flask import Flask, render_template, request, jsonify
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Create Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/mealplanner")
def mealplanner():
    return render_template("mealplanner.html")


@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json()
        user_input = data.get("message")

        response = client.models.generate_content(
            model="gemini-1.5-flash-latest",

            contents=user_input
        )

        return jsonify({"reply": response.text})

    except Exception as e:
        return jsonify({"reply": f"Backend Error: {str(e)}"})


if __name__ == "__main__":
    app.run(debug=True)
