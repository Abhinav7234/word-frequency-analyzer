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

## Improvements Made
- **HTML article extraction:** the first version counted raw page code (`http`, `div`, `span` dominated the results). It now parses saved web pages with BeautifulSoup, removes script, style, nav, header and footer tags, and keeps only paragraph text.
- **HTML detection by content:** pages are recognised by their `.html` / `.htm` extension or by `<html` near the start of the file, so a saved page is still parsed if the extension is unusual.
- **Sentiment analysis:** added overall sentiment scoring with NLTK's VADER (positive / negative / neutral, plus the compound score).
- **Automatic NLTK setup:** required NLTK data (stopwords, tokenizer, WordNet, VADER lexicon) is downloaded on first run only, so a fresh clone works without manual steps.
- **Input handling:** a clear error message for invalid paths, and pasted macOS paths (with quotes or backslashes) are cleaned automatically.
- **Code structure:** logic split into small functions (`load_text`, `top_words`, `sentiment`, `plot`) with a `main()` entry point.
- **Packaging:** added `requirements.txt` and `.gitignore` so the project installs and runs in one step.
- **Lemmatizer artifact fix:** the word "us" (as in the United States) was being reduced to "u" by the lemmatizer and counted as a keyword. It's now excluded as a stopword, and single-letter results are filtered out after lemmatizing.

## Limitations and Future Improvements

### Limitations
- **Sentiment on long text:** VADER is designed for short, informal text such as reviews and tweets. On long articles the compound score tends to saturate toward -1 or +1, so it should be read as a rough signal, not a verdict.
- **Article extraction is heuristic:** the tool pulls text from `<p>` tags, so results vary by website. Menu, banner or subscription text can leak into the word counts, and articles that don't use `<p>` tags may yield very little text.
- **Single words only:** words are counted one at a time, so phrases like "space marine" are treated as two separate words.
- **Frequency isn't importance:** common topic words can dominate the results, since the tool counts raw frequency and doesn't measure how distinctive a word is.

### Future improvements
- **Sentence-level sentiment:** score each sentence, then report the average and the most positive and negative sentences.
- **TF-IDF across multiple articles:** surface the words that are distinctive to each article, not just frequent.
- **Better extraction:** use a dedicated library such as `trafilatura` to isolate article text from page boilerplate.
- **Phrase detection:** count bigrams (two-word phrases) alongside single words.
- **Command-line options:** add `argparse` flags such as `--top` and `--no-plot`.
- **Tests:** add `pytest` unit tests for tokenizing, stopword removal and counting.

## Planned
- TF-IDF comparison across multiple articles
