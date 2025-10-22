"""
Sentiment Analysis Module
Analyzes sentiment from Twitter, news, and other sources
"""
import re
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import config
import os

# Disable transformers warnings and offline mode
os.environ['TRANSFORMERS_OFFLINE'] = '1'
os.environ['HF_DATASETS_OFFLINE'] = '1'


class SentimentAnalyzer:
    def __init__(self):
        try:
            self.vader = SentimentIntensityAnalyzer()
        except Exception as e:
            print(f"Warning: Could not initialize VADER: {e}")
            self.vader = None
    
    def clean_text(self, text):
        """Clean and preprocess text"""
        if not text:
            return ""
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        # Remove user mentions
        text = re.sub(r'@\w+', '', text)
        # Remove hashtags
        text = re.sub(r'#\w+', '', text)
        # Remove special characters
        text = re.sub(r'[^\w\s]', '', text)
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text.lower()
    
    def analyze_text_vader(self, text):
        """
        Analyze sentiment using VADER
        Returns score between -1 (negative) and 1 (positive)
        """
        if not text or not self.vader:
            return 0
        
        try:
            cleaned_text = self.clean_text(text)
            scores = self.vader.polarity_scores(cleaned_text)
            
            # Compound score ranges from -1 to 1
            return scores['compound']
        except Exception as e:
            print(f"Warning: VADER analysis failed: {e}")
            return 0
    
    def analyze_text_textblob(self, text):
        """
        Analyze sentiment using TextBlob
        Returns polarity score between -1 and 1
        """
        if not text:
            return 0
        
        cleaned_text = self.clean_text(text)
        blob = TextBlob(cleaned_text)
        
        return blob.sentiment.polarity
    
    def analyze_text(self, text):
        """
        Combined sentiment analysis using both VADER and TextBlob
        """
        vader_score = self.analyze_text_vader(text)
        textblob_score = self.analyze_text_textblob(text)
        
        # Average of both methods
        combined_score = (vader_score + textblob_score) / 2
        
        # Convert to 0-100 scale
        normalized_score = (combined_score + 1) * 50
        
        return {
            'score': normalized_score,
            'vader': vader_score,
            'textblob': textblob_score,
            'sentiment': self.get_sentiment_label(normalized_score)
        }
    
    def get_sentiment_label(self, score):
        """
        Convert numerical score to sentiment label
        """
        if score >= 60:
            return 'POSITIVE'
        elif score >= 40:
            return 'NEUTRAL'
        else:
            return 'NEGATIVE'
    
    def analyze_multiple_texts(self, texts):
        """
        Analyze sentiment for multiple texts and return aggregate score
        """
        if not texts:
            return {'score': 50, 'sentiment': 'NEUTRAL', 'count': 0}
        
        scores = []
        for text in texts:
            result = self.analyze_text(text)
            scores.append(result['score'])
        
        avg_score = sum(scores) / len(scores) if scores else 50
        
        return {
            'score': avg_score,
            'sentiment': self.get_sentiment_label(avg_score),
            'count': len(texts),
            'positive_count': len([s for s in scores if s >= 60]),
            'neutral_count': len([s for s in scores if 40 <= s < 60]),
            'negative_count': len([s for s in scores if s < 40])
        }
    
    def analyze_twitter_sentiment(self, stock_symbol, tweets):
        """
        Analyze sentiment from Twitter/X posts
        """
        if not tweets:
            return {'score': 50, 'sentiment': 'NEUTRAL', 'source': 'twitter'}
        
        tweet_texts = [tweet.get('text', '') for tweet in tweets if tweet.get('text')]
        result = self.analyze_multiple_texts(tweet_texts)
        result['source'] = 'twitter'
        result['symbol'] = stock_symbol
        
        return result
    
    def analyze_news_sentiment(self, articles):
        """
        Analyze sentiment from news articles
        """
        if not articles:
            return {'score': 50, 'sentiment': 'NEUTRAL', 'source': 'news'}
        
        # Combine title and description for better analysis
        texts = []
        for article in articles:
            title = article.get('title', '')
            description = article.get('description', '')
            texts.append(f"{title}. {description}")
        
        result = self.analyze_multiple_texts(texts)
        result['source'] = 'news'
        
        return result
    
    def calculate_sentiment_score(self, twitter_sentiment, news_sentiment):
        """
        Calculate combined sentiment score from multiple sources
        Weight: Twitter 40%, News 60%
        """
        twitter_score = twitter_sentiment.get('score', 50)
        news_score = news_sentiment.get('score', 50)
        
        # Weighted average
        combined_score = (twitter_score * 0.4) + (news_score * 0.6)
        
        return {
            'score': combined_score,
            'sentiment': self.get_sentiment_label(combined_score),
            'twitter': twitter_sentiment,
            'news': news_sentiment
        }
    
    def analyze_investor_sentiment(self, investor_posts):
        """
        Analyze sentiment from investor forums and expert opinions
        These carry more weight as they're from informed sources
        """
        if not investor_posts:
            return {'score': 50, 'sentiment': 'NEUTRAL', 'source': 'investors'}
        
        texts = [post.get('content', '') for post in investor_posts if post.get('content')]
        result = self.analyze_multiple_texts(texts)
        result['source'] = 'investors'
        
        # Boost the score slightly as expert opinions are more valuable
        result['score'] = min(100, result['score'] * 1.1)
        result['sentiment'] = self.get_sentiment_label(result['score'])
        
        return result
