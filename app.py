from flask import Flask, render_template, request, jsonify
import re
from collections import Counter

app = Flask(__name__)

def summarize_text(text, num_sentences=3):
    text = re.sub(r'\s+', ' ', text)
    sentences = re.split(r'(?<=[.!?]) +', text)

    if len(sentences) <= num_sentences:
        return text

    words = re.findall(r'\w+', text.lower())
    word_freq = Counter(words)

    sentence_scores = {}
    for sentence in sentences:
        for word in re.findall(r'\w+', sentence.lower()):
            if word in word_freq:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_freq[word]

    top_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:num_sentences]

    return "• " + "\n• ".join(top_sentences)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.get_json()
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"summary": "⚠️ Please enter some text."})

    summary = summarize_text(text)
    return jsonify({"summary": summary})


if __name__ == "__main__":
    app.run(debug=True)