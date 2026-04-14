import json
import os
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# locate corpus
script_dir = os.path.dirname(__file__)
corpus_path = os.path.join(script_dir, "..", "corpus.json")

# load corpus
with open(corpus_path, "r", encoding="utf-8") as f:
    corpus = json.load(f)

processed_sentences = [entry["processed_text"] for entry in corpus]
original_sentences = [entry["original_sentence"] for entry in corpus]
sources = [entry["source"] for entry in corpus]

# build TF-IDF model
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(processed_sentences)

print("\nClimate Change QA Chatbot")
print("Ask questions about climate change")
print("Type 'exit' to stop\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("Bot: Goodbye!")
        break

    # convert question to vector
    question_vector = vectorizer.transform([question.lower()])

    # compute similarity
    similarity = cosine_similarity(question_vector, tfidf_matrix).flatten()

    # get top 3 relevant sentences
    top_indices = similarity.argsort()[-3:][::-1]

    selected_sentences = []
    selected_sources = set()

    for i in top_indices:
        if similarity[i] > 0.1:
            selected_sentences.append(original_sentences[i])
            selected_sources.add(sources[i])

    if selected_sentences:

        # merge sentences into one paragraph
        answer = " ".join(selected_sentences)

        print("\nBot:", answer)
        print("Sources:", ", ".join(selected_sources), "\n")

    else:

        print("\nBot: I could not find a relevant answer in the corpus.\n")