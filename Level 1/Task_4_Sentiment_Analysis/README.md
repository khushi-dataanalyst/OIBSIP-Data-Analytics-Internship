
# Amazon Fine Food Reviews – Sentiment Analysis

## Project Overview
This project analyzes Amazon customer reviews using Natural Language Processing (NLP) and VADER Sentiment Analysis.

The objective is to identify positive, negative, and neutral customer opinions and understand customer feedback through visualizations.

## Objectives
- Clean customer review text.
- Handle missing and duplicate reviews.
- Perform sentiment classification.
- Compare sentiment with customer ratings.
- Generate word clouds.
- Visualize customer sentiment patterns.

## Dataset
- Dataset: Amazon Fine Food Reviews
- Original records: 568,454
- Original columns: 10
- Final analyzed reviews: 393,670

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK
- VADER Sentiment Analyzer
- WordCloud

## Data Processing Steps
1. Loaded Amazon customer reviews.
2. Checked required columns.
3. Removed reviews with missing ratings or text.
4. Removed duplicate reviews.
5. Cleaned review text.
6. Applied VADER sentiment analysis.
7. Classified reviews as Positive, Negative, or Neutral.
8. Compared sentiment with customer ratings.
9. Generated charts and word clouds.

## Sentiment Analysis Results

| Sentiment | Reviews | Percentage |
|---|---:|---:|
| Positive | 343,382 | 87.23% |
| Negative | 41,539 | 10.55% |
| Neutral | 8,749 | 2.22% |

Total analyzed reviews: 393,670

## Key Insights
- Positive sentiment represents the majority of analyzed reviews.
- Five-star ratings are the most common.
- Positive reviews frequently contain words such as good, great, and love.
- Negative reviews frequently contain words such as bad, taste, and product.
- Customer ratings and text sentiment provide complementary views of customer feedback.

## Visualizations
The project generates five visualizations:
1. Sentiment Distribution
2. Customer Rating Distribution
3. Sentiment Across Customer Ratings
4. Positive Review Word Cloud
5. Negative Review Word Cloud

## Project Structure
```text
Task_4_Sentiment_Analysis/
│
├── data/
│   ├── Reviews.csv
│   ├── analyzed_reviews.csv
│   ├── rating_sentiment_summary.csv
│   └── sentiment_summary.csv
│
├── charts/
│   ├── sentiment_distribution.png
│   ├── rating_distribution.png
│   ├── sentiment_by_rating.png
│   ├── positive_wordcloud.png
│   └── negative_wordcloud.png
│
├── screenshots/
├── analysis.py
└── README.md
```

## How to Run

Install the required libraries:

```bash
py -3.12 -m pip install pandas numpy matplotlib seaborn nltk wordcloud
```

Run the analysis:

```bash
py -3.12 analysis.py
```

## Conclusion
This project demonstrates how Natural Language Processing can be used to analyze customer opinions. VADER sentiment analysis helps classify reviews and understand customer feedback through numerical results and visualizations.
