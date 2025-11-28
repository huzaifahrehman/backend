from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import json
import os

app = Flask(__name__)
CORS(app)

# Use environment variable for OpenAI API key (safer than hardcoding)
OPENAI_KEY = os.environ.get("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")
client = OpenAI(api_key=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)

# Load mock database
with open("data.json", "r") as f:
    db = json.load(f)

# Function to get student info
def get_student_info(name):
    for s in db["students"]:
        if s["name"].lower() == name.lower():
            return s
    return None

@app.post("/chat")
def chat():
    user_msg = request.json.get("message")

    # Simple pattern detection: if message mentions "attendance"
    if "attendance" in user_msg.lower():
        # extract last word as name
        name = user_msg.strip().split(" ")[-1]
        student = get_student_info(name)
        if student:
            reply = f"{student['name']} of class {student['class']} has attendance {student['attendance']}."
        else:
            reply = "Student not found in database."
        return jsonify({"reply": reply})

    # Otherwise, send message to OpenAI API
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": user_msg}]
    )

    ai_reply = response.choices[0].message["content"]
    return jsonify({"reply": ai_reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True
