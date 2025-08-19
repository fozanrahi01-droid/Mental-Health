from textblob import TextBlob
import random

def analyze_mood(text):
    """
    Analyze the mood of the input text using sentiment analysis.
    Returns mood type and confidence percentage.
    """
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    
    if polarity > 0.2:
        mood = "positive"
        confidence = polarity * 100
    elif polarity < -0.2:
        mood = "negative"
        confidence = abs(polarity) * 100
    else:
        mood = "neutral"
        confidence = (1 - abs(polarity)) * 100
    
    # Add some random variation to make it feel more natural
    confidence = min(100, max(0, confidence + random.uniform(-5, 5)))
    
    return mood, confidence