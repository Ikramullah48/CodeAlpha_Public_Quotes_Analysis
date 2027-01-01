# Project Report — Public Quotes Analysis

## 1. Objective
Build a complete workflow that collects public text data, checks its quality, explores patterns,
communicates findings visually, and assigns simple positive/negative/neutral sentiment labels.

## 2. Task 1 — Web Scraping
**Tool:** Python, Requests, BeautifulSoup, Pandas  
**Source:** https://quotes.toscrape.com/  
The scraper extracts quote text, author, tags, page number, and source URL. It supports multiple
pages, uses a request timeout, handles common request errors, and pauses between requests.

## 3. Task 2 — Exploratory Data Analysis
Questions to investigate:
- How many quotes were collected?
- Are there missing or duplicate quotes?
- Which authors appear most often?
- How long are quotes, measured by word count?
- Which tags occur most frequently?
- What proportion of quotes are labelled positive, neutral, or negative by the baseline?

The analysis script prints shape, data types, missing values, duplicate counts, descriptive
statistics, author counts, and sentiment counts. It removes blank quotes and duplicate quote text.

## 4. Task 3 — Data Visualization
The script creates:
- `sentiment_distribution.png`
- `top_authors.png`
- `quote_length_distribution.png`
- `top_tags.png` (when tags are available)

Each chart answers a specific question and can be included in a report or presentation.

## 5. Task 4 — Sentiment Analysis
A transparent word-lexicon baseline counts positive and negative words. The difference is used
as a simple score:
- score > 0: Positive
- score < 0: Negative
- score = 0: Neutral

This method is suitable as a beginner demonstration, not a production classifier. It may miss
sarcasm, context, negation (for example, "not good"), and words outside the small lexicon.

## 6. Limitations
The source is a practice quote website. Its text is not a representative sample of all people,
customers, or social media users. Sentiment labels are approximate and depend on the included
word lists. Results should be interpreted as exploratory.

## 7. Conclusion
This project demonstrates a complete Python analytics pipeline aligned with the four CodeAlpha
task areas. Replace the demo CSV with `scraped_quotes.csv` after running the scraper to produce
results based on the live source.
