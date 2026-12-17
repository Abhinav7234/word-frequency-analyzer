# Word Frequency Analyzer

A command-line NLP tool that extracts the most frequent keywords from a text or HTML article.

## What it does
- Extracts article text from .html pages (removes menus, scripts, footers) or reads .txt files
- Tokenizes, removes stopwords, and lemmatizes with NLTK
- Shows the top 10 words as a table and a bar chart
- Vader Sentiment Analysis
- Scores overall sentiment (positive/negative/neutral) with NLTK's VADER
## Install
pip install -r requirements.txt

## Run
python WordFrequencyCounter.py path/to/article.html

## Example output
![Top words](chart.png)

## Tech
Python, NLTK, pandas, matplotlib, BeautifulSoup

## Limitations
- VADER is designed for short, informal text (reviews, tweets), so scores on long essays tend toward the extremes and are less reliable.
- HTML extraction keeps only `<p>` tags, so text in other elements (lists, headings, captions) is missed.
- Word counts are unigram only, so phrases like "space marine" are counted as separate words.

## Planned
- TF-IDF comparison across multiple articles
