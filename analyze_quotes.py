"""Clean, explore, visualize, and perform lexicon sentiment analysis on quotes."""
import argparse
import re
from collections import Counter
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

POSITIVE = {
    "love","happy","happiness","hope","great","good","beautiful","best","success",
    "kind","better","joy","wonderful","inspired","courage","freedom","friend","smile",
    "laugh","peace","win","strong","positive","brave","dream","bright","honest"
}
NEGATIVE = {
    "hate","sad","sadness","bad","worst","fear","pain","dark","failure","fail",
    "angry","anger","difficult","hard","wrong","evil","death","lose","lost",
    "weak","negative","terrible","苦","suffer","suffering","lonely","problem"
}

def tokenize(text):
    return re.findall(r"[a-zA-Z']+", str(text).lower())

def score_sentiment(text):
    words = tokenize(text)
    pos = sum(w in POSITIVE for w in words)
    neg = sum(w in NEGATIVE for w in words)
    score = pos - neg
    label = "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"
    return pd.Series([pos, neg, score, label])

def main(input_file):
    root = Path(__file__).resolve().parents[1]
    out = root / "outputs"
    out.mkdir(exist_ok=True)
    df = pd.read_csv(input_file)

    required = {"quote", "author"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Input file is missing required columns: {sorted(missing)}")

    print("\\n--- DATA OVERVIEW ---")
    print("Shape:", df.shape)
    print("\\nData types:\\n", df.dtypes)
    print("\\nMissing values:\\n", df.isna().sum())
    print("Duplicate quote rows:", df.duplicated(subset=["quote"]).sum())

    df["quote"] = df["quote"].fillna("").astype(str).str.strip()
    df["author"] = df["author"].fillna("Unknown").astype(str).str.strip()
    df = df[df["quote"].ne("")].drop_duplicates(subset=["quote"]).copy()
    df["word_count"] = df["quote"].apply(lambda x: len(tokenize(x)))
    df[["positive_word_count","negative_word_count","sentiment_score","sentiment"]] = df["quote"].apply(score_sentiment)

    df.to_csv(out / "analyzed_quotes.csv", index=False, encoding="utf-8-sig")
    df.describe(include="all").transpose().to_csv(out / "descriptive_statistics.csv", encoding="utf-8-sig")
    df.isna().sum().rename("missing_count").to_csv(out / "missing_values.csv", encoding="utf-8-sig")

    plt.figure(figsize=(8,5))
    counts = df["sentiment"].value_counts().reindex(["Positive","Neutral","Negative"], fill_value=0)
    plt.bar(counts.index, counts.values)
    plt.title("Quote Sentiment Distribution")
    plt.xlabel("Rule-based sentiment")
    plt.ylabel("Number of quotes")
    plt.tight_layout()
    plt.savefig(out / "sentiment_distribution.png", dpi=160)
    plt.close()

    plt.figure(figsize=(9,5))
    top_authors = df["author"].value_counts().head(10).sort_values()
    top_authors.plot(kind="barh")
    plt.title("Top 10 Authors by Number of Quotes")
    plt.xlabel("Number of quotes")
    plt.ylabel("Author")
    plt.tight_layout()
    plt.savefig(out / "top_authors.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8,5))
    plt.hist(df["word_count"], bins=15, edgecolor="black")
    plt.title("Distribution of Quote Length")
    plt.xlabel("Words per quote")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(out / "quote_length_distribution.png", dpi=160)
    plt.close()

    if "tags" in df.columns:
        tag_counter = Counter()
        for value in df["tags"].fillna(""):
            tag_counter.update(t.strip() for t in str(value).split("|") if t.strip())
        tag_df = pd.DataFrame(tag_counter.most_common(), columns=["tag","count"])
        tag_df.to_csv(out / "tag_frequency.csv", index=False, encoding="utf-8-sig")
        if not tag_df.empty:
            plot_data = tag_df.head(12).sort_values("count")
            plt.figure(figsize=(9,6))
            plt.barh(plot_data["tag"], plot_data["count"])
            plt.title("Most Common Quote Tags")
            plt.xlabel("Frequency")
            plt.tight_layout()
            plt.savefig(out / "top_tags.png", dpi=160)
            plt.close()

    print("\\n--- KEY RESULTS ---")
    print("Rows after cleaning:", len(df))
    print("Average words per quote:", round(df["word_count"].mean(), 2))
    print("\\nSentiment counts:\\n", df["sentiment"].value_counts())
    print("\\nTop authors:\\n", df["author"].value_counts().head(10))
    print(f"\\nOutputs saved in: {out}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Path to scraped or demo CSV")
    args = parser.parse_args()
    main(Path(args.input))
