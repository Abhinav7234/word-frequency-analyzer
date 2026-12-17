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

## Planned
- TF-IDF comparison across multiple articles
