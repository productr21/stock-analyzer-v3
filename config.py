"""
Configuration file for Indian Stock Analyzer
"""
import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
TWITTER_API_KEY = os.getenv('TWITTER_API_KEY', '')
TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET', '')
TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN', '')
TWITTER_ACCESS_SECRET = os.getenv('TWITTER_ACCESS_SECRET', '')
TWITTER_BEARER_TOKEN = os.getenv('TWITTER_BEARER_TOKEN', '')
NEWS_API_KEY = os.getenv('NEWS_API_KEY', '')
ALPHA_VANTAGE_KEY = os.getenv('ALPHA_VANTAGE_KEY', '')

# Stock Screening Parameters
MAX_STOCK_PRICE = 500  # Maximum stock price in INR
MIN_RETURN_THRESHOLD = 10  # Minimum expected return percentage
TOP_RECOMMENDATIONS = 10  # Number of stocks to recommend daily

# Timeframes for Analysis
TIMEFRAMES = {
    '15min': '15m',
    '1hour': '1h',
    'daily': '1d'
}

# Technical Indicator Parameters
RSI_PERIOD = 14
MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9
BB_PERIOD = 20
BB_STD = 2

# Scoring Weights (Total should be 100)
WEIGHTS = {
    'technical_score': 30,
    'sentiment_score': 20,
    'news_score': 15,
    'fundamental_score': 20,
    'volume_score': 10,
    'momentum_score': 5
}

# Risk Categories
RISK_LEVELS = {
    'LOW': (0, 30),
    'MEDIUM': (30, 60),
    'HIGH': (60, 100)
}

# Trading Recommendations
TRADING_HORIZON = {
    'DAY_TRADE': 1,      # 1 day
    'SWING_TRADE': 7,    # 1 week (preferred)
    'SHORT_TERM': 30,    # 1 month
    'LONG_TERM': 90      # 3 months
}

# Indian Stock Exchanges
NSE_SUFFIX = '.NS'  # National Stock Exchange
BSE_SUFFIX = '.BO'  # Bombay Stock Exchange

# Database
DB_PATH = 'stock_data.db'

# News Sources for Indian Market
NEWS_SOURCES = [
    'economic-times',
    'business-standard',
    'moneycontrol',
    'livemint'
]

# Cache Settings
CACHE_DURATION_MINUTES = 15  # Cache data for 15 minutes
