# CodeAlpha Project: Public Quotes Analysis

A beginner-friendly project covering all four CodeAlpha Data Analytics tasks:
1. Web Scraping
2. Exploratory Data Analysis (EDA)
3. Data Visualization
4. Sentiment Analysis

## Data source
The scraper targets the public practice website https://quotes.toscrape.com/.
It collects quote text, author, tags, and page number. The site is designed for scraping practice.
This is a quotes dataset, not a customer-review dataset. Sentiment scores describe wording in quotes
and must not be interpreted as customer satisfaction or public opinion polling.

## Project structure
- `src/scrape_quotes.py` — collects data from the website
- `src/analyze_quotes.py` — cleans data, performs EDA, creates charts, and runs lexicon sentiment
- `data/demo_quotes.csv` — small illustrative demo dataset, not claimed to be freshly scraped
- `outputs/` — generated charts and analysis tables
- `PROJECT_REPORT.md` — project report template and interpretation guide

## Run on Windows
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open Terminal and run:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Scrape live website data:
   ```bash
   python src/scrape_quotes.py --pages 10
   ```
   This saves `data/scraped_quotes.csv`. Respect the site's terms and avoid excessive requests.
5. Run analysis:
   ```bash
   python src/analyze_quotes.py --input data/scraped_quotes.csv
   ```
   Or analyze the included demo data:
   ```bash
   python src/analyze_quotes.py --input data/demo_quotes.csv
   ```

## Notes
- The scraper uses a short delay between pages and handles request errors.
- Sentiment is a transparent rule-based lexicon baseline. It is not a trained NLP model.
- A neutral result means the lexicon did not find enough positive or negative words; it does not prove the quote is emotionally neutral.
- For a stronger sentiment project, manually label a larger dataset and evaluate precision, recall, and F1-score.
