import sys
import os
from collections import Counter
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt


def ensure_nltk():
    resources = {
        "stopwords": "corpora/stopwords",
        "punkt_tab": "tokenizers/punkt_tab",
        "wordnet": "corpora/wordnet",
        "vader_lexicon": "sentiment/vader_lexicon.zip",
    }
    for pkg, path in resources.items():
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(pkg, quiet=True)


ensure_nltk()
STOP_WORDS = set(stopwords.words("english"))
STOP_WORDS.update({"us"})
lemmatizer = WordNetLemmatizer()


def top_words(text, n=10):
    tokens = word_tokenize(text.lower())
    tokens = [
        t for t in tokens
        if t.isalpha() and len(t) > 1 and t not in STOP_WORDS
    ]
    lemmas = [lemmatizer.lemmatize(t) for t in tokens]
    lemmas = [w for w in lemmas if len(w) > 1]
    return Counter(lemmas).most_common(n)


def sentiment(text):
    scores = SentimentIntensityAnalyzer().polarity_scores(text)
    c = scores["compound"]
    label = "positive" if c >= 0.05 else "negative" if c <= -0.05 else "neutral"
    return label, scores


def plot(df):
    plt.figure(figsize=(8, 4))
    plt.barh(df["Word"], df["Frequency"], color="steelblue")
    plt.gca().invert_yaxis()
    plt.xlabel("Frequency")
    plt.title("Top Word Frequencies (Lemmatized)")
    plt.tight_layout()
    plt.show()

def load_text(path):
    if not os.path.isfile(path):
        sys.exit(f"Error: '{path}' is not a file. Check the path and try again.")
    with open(path, encoding="utf-8") as f:
        raw = f.read()

        if path.lower().endswith((".html", ".htm")) or "<html" in raw[:2000].lower():
            soup = BeautifulSoup(raw, "html.parser")
            # remove scripts, styles, menus, footers
            for tag in soup(["script", "style", "nav", "header", "footer"]):
                tag.decompose()
            paragraphs = soup.find_all("p")
            return " ".join(p.get_text() for p in paragraphs)
        raw = f.read()
        return raw



def main():
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = input("Path to text file: ").strip().strip("'\"").replace("\\","" )

    text = load_text(path)

    df = pd.DataFrame(top_words(text), columns=["Word", "Frequency"])
    print(df)

    label, scores = sentiment(text)
    print(f"\nOverall sentiment: {label} (compound score: {scores['compound']})")

    plot(df)
if __name__ == "__main__":
    main()

