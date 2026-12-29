
from pathlib import Path
import re

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import nltk

from nltk.sentiment import SentimentIntensityAnalyzer
from wordcloud import WordCloud


# -----------------------------------------
# 1. PROJECT PATHS
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CHARTS_DIR = BASE_DIR / "charts"

INPUT_FILE = DATA_DIR / "Reviews.csv"

CHARTS_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


# -----------------------------------------
# 2. DOWNLOAD VADER LEXICON
# -----------------------------------------

print("\nSTEP 1: PREPARING SENTIMENT ANALYZER")

try:
    nltk.data.find("sentiment/vader_lexicon.zip")
except LookupError:
    nltk.download("vader_lexicon")

sia = SentimentIntensityAnalyzer()

print("VADER sentiment analyzer ready!")


# -----------------------------------------
# 3. LOAD DATASET
# -----------------------------------------

print("\nSTEP 2: LOADING AMAZON REVIEWS")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        "Reviews.csv not found inside the data folder."
    )

df = pd.read_csv(INPUT_FILE)

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)
print("\nDataset columns:")
print(df.columns.tolist())


# -----------------------------------------
# 4. CHECK REQUIRED COLUMNS
# -----------------------------------------

print("\nSTEP 3: CHECKING REQUIRED COLUMNS")

required_columns = ["Score", "Text"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Required columns are missing: {missing_columns}"
    )

df = df.copy()

print("Required columns are available!")


# -----------------------------------------
# 5. HANDLE MISSING VALUES
# -----------------------------------------

print("\nSTEP 4: HANDLING MISSING VALUES")

print("Missing values before cleaning:")
print(df[["Score", "Text"]].isnull().sum())

df = df.dropna(subset=["Score", "Text"])

df["Text"] = df["Text"].astype(str).str.strip()

df = df[df["Text"] != ""]

print("Shape after removing missing reviews:", df.shape)


# -----------------------------------------
# 6. REMOVE DUPLICATES
# -----------------------------------------

print("\nSTEP 5: REMOVING DUPLICATES")

duplicate_count = df.duplicated(
    subset=["Score", "Text"]
).sum()

print("Duplicate reviews found:", duplicate_count)

df = df.drop_duplicates(
    subset=["Score", "Text"]
).copy()

print("Shape after removing duplicates:", df.shape)


# -----------------------------------------
# 7. CLEAN REVIEW TEXT
# -----------------------------------------

print("\nSTEP 6: CLEANING REVIEW TEXT")


def clean_text(text):

    text = text.lower()

    text = re.sub(r"http\S+|www\S+", "", text)

    text = re.sub(r"<.*?>", "", text)

    text = re.sub(r"[^a-z\s']", " ", text)

    text = re.sub(r"\s+", " ", text).strip()

    return text


df["CleanedText"] = df["Text"].apply(clean_text)

df = df[df["CleanedText"] != ""].copy()

print("Review text cleaned successfully!")


# -----------------------------------------
# 8. PERFORM SENTIMENT ANALYSIS
# -----------------------------------------

print("\nSTEP 7: PERFORMING SENTIMENT ANALYSIS")

scores = df["Text"].apply(sia.polarity_scores)

df["Negative"] = scores.apply(lambda x: x["neg"])
df["Neutral"] = scores.apply(lambda x: x["neu"])
df["Positive"] = scores.apply(lambda x: x["pos"])
df["Compound"] = scores.apply(lambda x: x["compound"])


def classify_sentiment(compound_score):

    if compound_score >= 0.05:
        return "Positive"

    elif compound_score <= -0.05:
        return "Negative"

    else:
        return "Neutral"


df["Sentiment"] = df["Compound"].apply(
    classify_sentiment
)

print("Sentiment analysis completed!")


# -----------------------------------------
# 9. COMPARE SENTIMENT WITH RATINGS
# -----------------------------------------

print("\nSTEP 8: COMPARING SENTIMENT WITH RATINGS")

df["Score"] = pd.to_numeric(
    df["Score"], errors="coerce"
)

rating_sentiment = pd.crosstab(
    df["Score"],
    df["Sentiment"]
)

print(rating_sentiment)


# -----------------------------------------
# 10. SENTIMENT SUMMARY
# -----------------------------------------

print("\nSTEP 9: SENTIMENT SUMMARY")

sentiment_counts = df["Sentiment"].value_counts()

print(sentiment_counts)

sentiment_percentages = (
    df["Sentiment"].value_counts(normalize=True) * 100
).round(2)

print("\nSentiment percentages:")
print(sentiment_percentages)


# -----------------------------------------
# 11. SAVE RESULTS
# -----------------------------------------

print("\nSTEP 10: SAVING ANALYZED DATA")

OUTPUT_FILE = DATA_DIR / "analyzed_reviews.csv"

df.to_csv(OUTPUT_FILE, index=False)

rating_sentiment.to_csv(
    DATA_DIR / "rating_sentiment_summary.csv"
)

sentiment_counts.to_csv(
    DATA_DIR / "sentiment_summary.csv"
)

print("Analyzed dataset saved successfully!")


# -----------------------------------------
# 12. SENTIMENT DISTRIBUTION CHART
# -----------------------------------------

print("\nSTEP 11: GENERATING CHARTS")

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Sentiment",
    hue="Sentiment",
    order=["Positive", "Neutral", "Negative"],
    palette="Set2",
    legend=False
)

plt.title("Amazon Customer Review Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "sentiment_distribution.png",
    dpi=300
)

plt.close()


# -----------------------------------------
# 13. RATING DISTRIBUTION
# -----------------------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Score",
    hue="Score",
    palette="viridis",
    legend=False
)

plt.title("Customer Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Reviews")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "rating_distribution.png",
    dpi=300
)

plt.close()


# -----------------------------------------
# 14. SENTIMENT BY RATING
# -----------------------------------------

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="Score",
    hue="Sentiment",
    palette="Set2"
)

plt.title("Sentiment Across Customer Ratings")
plt.xlabel("Customer Rating")
plt.ylabel("Number of Reviews")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "sentiment_by_rating.png",
    dpi=300
)

plt.close()


# -----------------------------------------
# 15. WORD CLOUDS
# -----------------------------------------

positive_text = " ".join(
    df.loc[df["Sentiment"] == "Positive", "CleanedText"].head(50000)
)

negative_text = " ".join(
    df.loc[df["Sentiment"] == "Negative", "CleanedText"].head(50000)
)

if positive_text.strip():

    positive_cloud = WordCloud(
        width=1200,
        height=600,
        background_color="white",
        max_words=100
    ).generate(positive_text)

    plt.figure(figsize=(12, 6))
    plt.imshow(positive_cloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Positive Review Word Cloud")

    plt.savefig(
        CHARTS_DIR / "positive_wordcloud.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


if negative_text.strip():

    negative_cloud = WordCloud(
        width=1200,
        height=600,
        background_color="white",
        max_words=100
    ).generate(negative_text)

    plt.figure(figsize=(12, 6))
    plt.imshow(negative_cloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Negative Review Word Cloud")

    plt.savefig(
        CHARTS_DIR / "negative_wordcloud.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# -----------------------------------------
# 16. FINAL PROJECT SUMMARY
# -----------------------------------------

print("\n" + "=" * 55)
print("AMAZON REVIEW SENTIMENT ANALYSIS COMPLETED!")
print("=" * 55)

print("Total analyzed reviews:", len(df))
print("\nSentiment distribution:")
print(sentiment_counts)

print("\nSentiment percentages:")
print(sentiment_percentages)

print("\nAnalyzed data:", OUTPUT_FILE)
print("Charts saved in:", CHARTS_DIR)
