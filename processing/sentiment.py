from textblob import TextBlob
from processing.preprocess import clean_text

def analyze_sentiment(text: str) -> str:
    cleaned_text = clean_text(text)
    polarity = TextBlob(cleaned_text).sentiment.polarity

    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"
