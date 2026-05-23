from flask import Flask, render_template, request, jsonify
import json
import random
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load intents
with open("intents.json") as file:
    data = json.load(file)

patterns = []
responses = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        patterns.append(pattern)
        responses.append(intent["responses"])

# Train Vectorizer
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(patterns)

# Chatbot response function
def chatbot_response(user_input):
    user_vec = vectorizer.transform([user_input])

    similarity = cosine_similarity(user_vec, X)
    index = similarity.argmax()

    if similarity[0][index] > 0.2:
        return random.choice(responses[index])
    else:
        return "Sorry, I didn't understand that."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_text = request.form["msg"]
    return jsonify({"reply": chatbot_response(user_text)})

if __name__ == "__main__":
    app.run(debug=True)