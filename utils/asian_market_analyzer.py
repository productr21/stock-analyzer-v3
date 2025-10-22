"""
Hong Kong and China Market Specific Analyzers
Focuses on regulatory filings, policy impact, and regional factors
"""
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import pandas as pd
import yfinance as yf


class HongKongMarketAnalyzer:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def analyze_regulatory_filings(self, symbol):
        """
        Analyze HKEX regulatory filings and disclosures
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            # Check company status
            if info.get('regularMarketPrice'):
                score += 10
                signals.append("✓ Active HKEX listing")
            
            # Check for H-shares or Red chips
            if 'china' in info.get('longName', '').lower():
                signals.append("🇨🇳 Mainland China exposure")
        
        except Exception as e:
            print(f"Error analyzing HK regulatory for {symbol}: {e}")
        
        return {
            'score': min(100, score),
            'signals': signals
        }
    
    def analyze_mainland_policy_impact(self, symbol):
        """
        Analyze impact of mainland China policies
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            # Sector-specific policy risks
            sector = info.get('sector', '')
            
            high_policy_sectors = ['Technology', 'Education', 'Real Estate', 'Gaming']
            if sector in high_policy_sectors:
                score -= 10
                signals.append(f"⚠ High policy risk sector: {sector}")
            
            # Check for recent policy-related news
            news = stock.news[:5] if hasattr(stock, 'news') else []
            policy_keywords = ['policy', 'regulation', 'crackdown', 'government', 'beijing']
            
            for article in news:
                title = article.get('title', '').lower()
                if any(keyword in title for keyword in policy_keywords):
                    signals.append(f"📋 Policy news: {article.get('title', '')[:60]}...")
                    break
        
        except Exception as e:
            print(f"Error analyzing mainland policy for {symbol}: {e}")
        
        return {
            'score': score,
            'signals': signals
        }
    
    def analyze_connect_flow(self, symbol):
        """
        Analyze Stock Connect (Northbound/Southbound) flow
        """
        score = 50
        signals = []
        
        try:
            # In production, fetch actual Connect flow data from HKEX
            # For now, use volume as proxy
            stock = yf.Ticker(symbol)
            hist = stock.history(period='5d')
            
            if not hist.empty:
                avg_volume = hist['Volume'].mean()
                recent_volume = hist['Volume'].iloc[-1]
                
                if recent_volume > avg_volume * 1.5:
                    score += 20
                    signals.append("✓ High trading volume - possible Connect flow")
                elif recent_volume > avg_volume * 1.2:
                    score += 10
                    signals.append("○ Increased volume detected")
        
        except Exception as e:
            print(f"Error analyzing Connect flow for {symbol}: {e}")
        
        return {
            'score': min(100, score),
            'signals': signals
        }
    
    def comprehensive_hk_analysis(self, symbol):
        """
        Perform comprehensive Hong Kong market analysis
        """
        print(f"  - Hong Kong Market Analysis for {symbol}...")
        
        regulatory_result = self.analyze_regulatory_filings(symbol)
        policy_result = self.analyze_mainland_policy_impact(symbol)
        connect_result = self.analyze_connect_flow(symbol)
        
        # Get fundamental data
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            fundamental_score = 50
            if info.get('returnOnEquity', 0) > 0.15:
                fundamental_score += 20
            if info.get('debtToEquity', 100) < 0.5:
                fundamental_score += 15
        except:
            fundamental_score = 50
        
        # Calculate weighted score
        from market_config import MARKET_WEIGHTS
        weights = MARKET_WEIGHTS['HONG_KONG']
        
        total_score = (
            regulatory_result['score'] * (weights['regulatory_score'] / 100) +
            policy_result['score'] * (weights['mainland_policy_score'] / 100) +
            connect_result['score'] * (weights['connect_flow_score'] / 100) +
            fundamental_score * (weights['fundamental_score'] / 100)
        )
        
        all_signals = (
            regulatory_result['signals'] +
            policy_result['signals'] +
            connect_result['signals']
        )
        
        return {
            'total_score': round(total_score, 2),
            'regulatory_score': regulatory_result['score'],
            'mainland_policy_score': policy_result['score'],
            'connect_flow_score': connect_result['score'],
            'fundamental_score': fundamental_score,
            'signals': all_signals
        }


class ChinaMarketAnalyzer:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def analyze_government_policy(self, symbol):
        """
        Analyze government policy impact and regulatory environment
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            sector = info.get('sector', '')
            
            # Favored sectors
            favored_sectors = ['Industrials', 'Materials', 'Energy', 'Utilities']
            if sector in favored_sectors:
                score += 15
                signals.append(f"✓ Government-favored sector: {sector}")
            
            # High-risk sectors
            risky_sectors = ['Technology', 'Communication Services', 'Real Estate']
            if sector in risky_sectors:
                score -= 15
                signals.append(f"⚠ Regulatory scrutiny sector: {sector}")
            
            # Check for SOE (State-Owned Enterprise)
            company_name = info.get('longName', '').lower()
            soe_keywords = ['china', 'state', 'national', 'petrochina', 'sinopec']
            if any(keyword in company_name for keyword in soe_keywords):
                score += 10
                signals.append("🏛 State-owned enterprise")
        
        except Exception as e:
            print(f"Error analyzing policy for {symbol}: {e}")
        
        return {
            'score': min(100, max(0, score)),
            'signals': signals
        }
    
    def analyze_regulatory_environment(self, symbol):
        """
        Analyze CSRC and regulatory compliance
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            # Check listing status
            if info.get('regularMarketPrice'):
                score += 10
                signals.append("✓ Active A-share listing")
            
            # Check for recent regulatory news
            news = stock.news[:5] if hasattr(stock, 'news') else []
            reg_keywords = ['csrc', 'regulatory', 'compliance', 'investigation', 'penalty']
            
            for article in news:
                title = article.get('title', '').lower()
                if any(keyword in title for keyword in reg_keywords):
                    score -= 15
                    signals.append(f"⚠ Regulatory news: {article.get('title', '')[:60]}...")
                    break
        
        except Exception as e:
            print(f"Error analyzing regulatory for {symbol}: {e}")
        
        return {
            'score': min(100, max(0, score)),
            'signals': signals
        }
    
    def analyze_sector_trends(self, symbol):
        """
        Analyze sector-specific trends and government initiatives
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            sector = info.get('sector', '')
            industry = info.get('industry', '')
            
            # Belt & Road related
            bri_keywords = ['infrastructure', 'construction', 'railway', 'port']
            if any(keyword in industry.lower() for keyword in bri_keywords):
                score += 15
                signals.append("🌏 Belt & Road Initiative exposure")
            
            # Green energy push
            green_keywords = ['renewable', 'solar', 'wind', 'electric', 'battery']
            if any(keyword in industry.lower() for keyword in green_keywords):
                score += 15
                signals.append("🌱 Green energy sector")
            
            # Semiconductor self-sufficiency
            if 'semiconductor' in industry.lower() or 'chip' in industry.lower():
                score += 10
                signals.append("💻 Semiconductor sector - strategic priority")
        
        except Exception as e:
            print(f"Error analyzing sector trends for {symbol}: {e}")
        
        return {
            'score': min(100, score),
            'signals': signals
        }
    
    def comprehensive_china_analysis(self, symbol):
        """
        Perform comprehensive China market analysis
        """
        print(f"  - China Market Analysis for {symbol}...")
        
        policy_result = self.analyze_government_policy(symbol)
        regulatory_result = self.analyze_regulatory_environment(symbol)
        sector_result = self.analyze_sector_trends(symbol)
        
        # Get fundamental data
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            fundamental_score = 50
            if info.get('returnOnEquity', 0) > 0.12:
                fundamental_score += 15
            if info.get('profitMargins', 0) > 0.10:
                fundamental_score += 15
        except:
            fundamental_score = 50
        
        # Calculate weighted score
        from market_config import MARKET_WEIGHTS
        weights = MARKET_WEIGHTS['CHINA']
        
        total_score = (
            policy_result['score'] * (weights['policy_score'] / 100) +
            regulatory_result['score'] * (weights['regulatory_score'] / 100) +
            fundamental_score * (weights['fundamental_score'] / 100) +
            sector_result['score'] * (weights['sector_trend_score'] / 100)
        )
        
        all_signals = (
            policy_result['signals'] +
            regulatory_result['signals'] +
            sector_result['signals']
        )
        
        return {
            'total_score': round(total_score, 2),
            'policy_score': policy_result['score'],
            'regulatory_score': regulatory_result['score'],
            'fundamental_score': fundamental_score,
            'sector_trend_score': sector_result['score'],
            'signals': all_signals
        }
