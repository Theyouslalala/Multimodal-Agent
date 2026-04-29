from transformers import pipeline

def analyze_text_emotion(text):
    sentiment_analysis = pipeline('sentiment-analysis')
    result = sentiment_analysis(text)
    return result[0]['label']
