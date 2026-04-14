# import nltk
# import os
# import re
# import json
# from nltk.corpus import stopwords
# from nltk.tokenize import word_tokenize, sent_tokenize
# from nltk.stem import WordNetLemmatizer

# # Download required datasets (only needed first time)
# nltk.download('punkt')
# nltk.download('stopwords')
# nltk.download('wordnet')

# # Initialize NLP tools
# stop_words = set(stopwords.words('english'))
# lemmatizer = WordNetLemmatizer()

# # Find the script directory
# script_dir = os.path.dirname(__file__)

# # Locate the data folder
# data_dir = os.path.join(script_dir, "..", "data")

# # Source files
# sources = {
#     "Wikipedia": "wikipedia_raw.txt",
#     "Blog": "blog_raw.txt",
#     "PDF": "pdf_raw.txt"
# }

# def preprocess_sentence(sentence):

#     # Remove citation numbers like [7]
#     sentence = re.sub(r"\[\d+\]", "", sentence)

#     # Convert to lowercase
#     sentence = sentence.lower()

#     # Tokenize words
#     tokens = word_tokenize(sentence)

#     processed_words = []

#     for word in tokens:

#         # Keep only alphabetic words and remove stopwords
#         if word.isalpha() and word not in stop_words:

#             # Lemmatization
#             lemma = lemmatizer.lemmatize(word)

#             processed_words.append(lemma)

#     return " ".join(processed_words)


# corpus = []

# # Process each source file
# for source_name, filename in sources.items():

#     file_path = os.path.join(data_dir, filename)

#     with open(file_path, "r", encoding="utf-8") as f:
#         raw_text = f.read()

#     print("\nProcessing source:", source_name)

#     # Split text into sentences
#     sentences = sent_tokenize(raw_text)

#     for sentence in sentences:

#         processed = preprocess_sentence(sentence)

#         if processed.strip() != "":
#             # remove citation numbers from original sentence
#             clean_original = re.sub(r"\[\d+\]", "", sentence)


#             corpus.append({
#                 "source": source_name,
#                 "topic": "Climate Change",
#                 "original_sentence": sentence,
#                 "processed_text": processed
#             })

# # Save corpus file
# output_path = os.path.join(script_dir, "..", "corpus.json")

# with open(output_path, "w", encoding="utf-8") as f:
#     json.dump(corpus, f, indent=4)

# print("\nCorpus created successfully!")
# print("Total sentences collected:", len(corpus))


import nltk
import os
import re
import json
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import WordNetLemmatizer

# download NLP resources (runs only first time)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# initialize NLP tools
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

# locate project directories
script_dir = os.path.dirname(__file__)
data_dir = os.path.join(script_dir, "..", "data")

# source files
sources = {
    "Wikipedia": "wikipedia_raw.txt",
    "Blog": "blog_raw.txt",
    "PDF": "pdf_raw.txt"
}

# preprocessing function
def preprocess_sentence(sentence):

    sentence = sentence.lower()

    tokens = word_tokenize(sentence)

    processed_words = []

    for word in tokens:

        if word.isalpha() and word not in stop_words:

            lemma = lemmatizer.lemmatize(word)

            processed_words.append(lemma)

    return " ".join(processed_words)


corpus = []

# process each source
for source_name, filename in sources.items():

    file_path = os.path.join(data_dir, filename)

    with open(file_path, "r", encoding="utf-8") as f:
        raw_text = f.read()

    print("\nProcessing source:", source_name)

    # remove citation numbers like [7], [10]
    raw_text = re.sub(r"\[\d+\]", "", raw_text)

    # remove extra whitespace
    raw_text = re.sub(r"\s+", " ", raw_text)

    # split into sentences
    sentences = sent_tokenize(raw_text)

    for sentence in sentences:

        sentence = sentence.strip()

        processed = preprocess_sentence(sentence)

        if processed != "":

            corpus.append({
                "source": source_name,
                "topic": "Climate Change",
                "original_sentence": sentence,
                "processed_text": processed
            })


# save corpus file
output_path = os.path.join(script_dir, "..", "corpus.json")

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(corpus, f, indent=4)

print("\nCorpus created successfully!")
print("Total sentences collected:", len(corpus))