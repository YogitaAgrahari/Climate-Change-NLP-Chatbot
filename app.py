import json
import os
import numpy as np
from flask import Flask, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# load corpus
script_dir = os.path.dirname(__file__)
corpus_path = os.path.join(script_dir, "..", "corpus.json")

with open(corpus_path, "r", encoding="utf-8") as f:
    corpus = json.load(f)

processed = [entry["processed_text"] for entry in corpus]
original = [entry["original_sentence"] for entry in corpus]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(processed)

@app.route("/ask", methods=["POST"])
def ask():

    question = request.json["question"]

    q_vec = vectorizer.transform([question.lower()])

    similarity = cosine_similarity(q_vec, tfidf_matrix).flatten()

    top_indices = similarity.argsort()[-3:][::-1]

    answers = []

    for i in top_indices:
        if similarity[i] > 0.1:
            answers.append(original[i])

    return jsonify({"answer": " ".join(answers)})

if __name__ == "__main__":
    app.run(debug=True)