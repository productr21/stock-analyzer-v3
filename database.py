"""
Database module for storing and retrieving stock analysis data
"""
import sqlite3
from datetime import datetime
import json
import pandas as pd
from config import DB_PATH


class StockDatabase:
    def __init__(self):
        self.db_path = DB_PATH
        self.init_database()
    
    def get_connection(self):
        """Create database connection"""
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Stock Analysis Results Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS stock_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                company_name TEXT,
                current_price REAL,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                technical_score REAL,
                sentiment_score REAL,
                news_score REAL,
                fundamental_score REAL,
                volume_score REAL,
                momentum_score REAL,
                total_score REAL,
                risk_score REAL,
                recommendation TEXT,
                trading_horizon TEXT,
                target_1 REAL,
                target_2 REAL,
                target_3 REAL,
                stop_loss REAL,
                expected_return REAL,
                analysis_data TEXT
            )
        ''')
        
        # Stock Price History Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS price_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                timestamp TIMESTAMP,
                timeframe TEXT,
                open REAL,
                high REAL,
                low REAL,
                close REAL,
                volume INTEGER
            )
        ''')
        
        # Sentiment Data Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sentiment_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                source TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                sentiment_score REAL,
                text_content TEXT
            )
        ''')
        
        # News Articles Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS news_articles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                title TEXT,
                source TEXT,
                url TEXT,
                published_date TIMESTAMP,
                sentiment REAL,
                summary TEXT
            )
        ''')
        
        # Create indexes for faster queries
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_symbol ON stock_analysis(symbol)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_date ON stock_analysis(analysis_date)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_score ON stock_analysis(total_score)')
        
        conn.commit()
        conn.close()
    
    def save_analysis(self, analysis_data):
        """Save stock analysis results"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO stock_analysis (
                symbol, company_name, current_price, technical_score,
                sentiment_score, news_score, fundamental_score, volume_score,
                momentum_score, total_score, risk_score, recommendation,
                trading_horizon, target_1, target_2, target_3, stop_loss,
                expected_return, analysis_data
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            analysis_data['symbol'],
            analysis_data['company_name'],
            analysis_data['current_price'],
            analysis_data['technical_score'],
            analysis_data['sentiment_score'],
            analysis_data['news_score'],
            analysis_data['fundamental_score'],
            analysis_data['volume_score'],
            analysis_data['momentum_score'],
            analysis_data['total_score'],
            analysis_data['risk_score'],
            analysis_data['recommendation'],
            analysis_data['trading_horizon'],
            analysis_data['target_1'],
            analysis_data['target_2'],
            analysis_data['target_3'],
            analysis_data['stop_loss'],
            analysis_data['expected_return'],
            json.dumps(analysis_data.get('details', {}))
        ))
        
        conn.commit()
        conn.close()
    
    def get_latest_analysis(self, limit=10):
        """Get latest stock analysis results"""
        conn = self.get_connection()
        query = '''
            SELECT * FROM stock_analysis 
            WHERE DATE(analysis_date) = DATE('now')
            ORDER BY total_score DESC
            LIMIT ?
        '''
        df = pd.read_sql_query(query, conn, params=(limit,))
        conn.close()
        return df
    
    def get_stock_history(self, symbol, days=30):
        """Get historical analysis for a specific stock"""
        conn = self.get_connection()
        query = '''
            SELECT * FROM stock_analysis 
            WHERE symbol = ? 
            AND analysis_date >= datetime('now', '-' || ? || ' days')
            ORDER BY analysis_date DESC
        '''
        df = pd.read_sql_query(query, conn, params=(symbol, days))
        conn.close()
        return df
    
    def save_sentiment(self, symbol, source, sentiment_score, text_content):
        """Save sentiment data"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO sentiment_data (symbol, source, sentiment_score, text_content)
            VALUES (?, ?, ?, ?)
        ''', (symbol, source, sentiment_score, text_content))
        
        conn.commit()
        conn.close()
    
    def save_news(self, symbol, title, source, url, published_date, sentiment, summary):
        """Save news article"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO news_articles (symbol, title, source, url, published_date, sentiment, summary)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (symbol, title, source, url, published_date, sentiment, summary))
        
        conn.commit()
        conn.close()
    
    def clear_old_data(self, days=30):
        """Clear data older than specified days"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            DELETE FROM stock_analysis 
            WHERE analysis_date < datetime('now', '-' || ? || ' days')
        ''', (days,))
        
        cursor.execute('''
            DELETE FROM sentiment_data 
            WHERE timestamp < datetime('now', '-' || ? || ' days')
        ''', (days,))
        
        cursor.execute('''
            DELETE FROM news_articles 
            WHERE published_date < datetime('now', '-' || ? || ' days')
        ''', (days,))
        
        conn.commit()
        conn.close()
