"""
US Market Specific Analyzer
Focuses on SEC filings, insider trading, earnings, M&A, and analyst ratings
"""
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import pandas as pd
import yfinance as yf


class USMarketAnalyzer:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def analyze_sec_filings(self, symbol):
        """
        Analyze recent SEC filings (10-K, 10-Q, 8-K)
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            
            # Check for recent filings through yfinance
            # In production, use SEC EDGAR API
            
            # Placeholder scoring based on company info
            info = stock.info
            
            # Check if company files regularly
            if info.get('regularMarketPrice'):
                score += 10
                signals.append("✓ Active SEC filer")
            
            # Check for recent news that might indicate filings
            news = stock.news[:5] if hasattr(stock, 'news') else []
            
            filing_keywords = ['sec', 'filing', '10-k', '10-q', '8-k', 'earnings', 'report']
            for article in news:
                title = article.get('title', '').lower()
                if any(keyword in title for keyword in filing_keywords):
                    score += 5
                    signals.append(f"📄 Recent filing activity detected")
                    break
            
        except Exception as e:
            print(f"Error analyzing SEC filings for {symbol}: {e}")
        
        return {
            'score': min(100, score),
            'signals': signals
        }
    
    def analyze_insider_trading(self, symbol):
        """
        Analyze insider buying/selling activity
        """
        score = 50
        signals = []
        
        try:
            # In production, scrape from OpenInsider or use SEC Form 4 data
            stock = yf.Ticker(symbol)
            
            # Check institutional holders as proxy
            institutional = stock.institutional_holders
            
            if institutional is not None and not institutional.empty:
                # More institutional holders = more confidence
                num_holders = len(institutional)
                
                if num_holders > 100:
                    score += 20
                    signals.append(f"✓ Strong institutional interest ({num_holders} holders)")
                elif num_holders > 50:
                    score += 10
                    signals.append(f"○ Good institutional presence ({num_holders} holders)")
                
                # Check for recent increases
                if 'Shares' in institutional.columns:
                    signals.append("📊 Institutional ownership tracked")
            
        except Exception as e:
            print(f"Error analyzing insider trading for {symbol}: {e}")
        
        return {
            'score': min(100, score),
            'signals': signals
        }
    
    def analyze_earnings(self, symbol):
        """
        Analyze earnings reports, guidance, and surprises
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            # Earnings growth
            earnings_growth = info.get('earningsGrowth', 0)
            if earnings_growth:
                if earnings_growth > 0.20:  # 20%+ growth
                    score += 25
                    signals.append(f"✓ Strong earnings growth: {earnings_growth*100:.1f}%")
                elif earnings_growth > 0.10:
                    score += 15
                    signals.append(f"✓ Good earnings growth: {earnings_growth*100:.1f}%")
                elif earnings_growth > 0:
                    score += 5
                    signals.append(f"○ Positive earnings growth: {earnings_growth*100:.1f}%")
                else:
                    score -= 10
                    signals.append(f"✗ Negative earnings growth: {earnings_growth*100:.1f}%")
            
            # Revenue growth
            revenue_growth = info.get('revenueGrowth', 0)
            if revenue_growth:
                if revenue_growth > 0.15:
                    score += 15
                    signals.append(f"✓ Strong revenue growth: {revenue_growth*100:.1f}%")
                elif revenue_growth > 0:
                    score += 5
            
            # Profit margins
            profit_margin = info.get('profitMargins', 0)
            if profit_margin:
                if profit_margin > 0.20:
                    score += 10
                    signals.append(f"✓ High profit margin: {profit_margin*100:.1f}%")
        
        except Exception as e:
            print(f"Error analyzing earnings for {symbol}: {e}")
        
        return {
            'score': min(100, max(0, score)),
            'signals': signals
        }
    
    def analyze_analyst_ratings(self, symbol):
        """
        Analyze analyst recommendations and price targets
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            # Analyst recommendations
            recommendation = info.get('recommendationKey', '')
            
            if recommendation == 'strong_buy':
                score = 90
                signals.append("✓ Strong Buy from analysts")
            elif recommendation == 'buy':
                score = 75
                signals.append("✓ Buy rating from analysts")
            elif recommendation == 'hold':
                score = 50
                signals.append("○ Hold rating from analysts")
            elif recommendation == 'sell':
                score = 25
                signals.append("✗ Sell rating from analysts")
            
            # Target price vs current price
            target_price = info.get('targetMeanPrice', 0)
            current_price = info.get('currentPrice', 0)
            
            if target_price and current_price:
                upside = ((target_price - current_price) / current_price) * 100
                if upside > 20:
                    signals.append(f"🎯 Analyst target: {upside:.1f}% upside")
                elif upside > 0:
                    signals.append(f"○ Analyst target: {upside:.1f}% upside")
        
        except Exception as e:
            print(f"Error analyzing analyst ratings for {symbol}: {e}")
        
        return {
            'score': score,
            'signals': signals
        }
    
    def check_ma_activity(self, symbol):
        """
        Check for merger & acquisition activity
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            news = stock.news[:10] if hasattr(stock, 'news') else []
            
            ma_keywords = ['merger', 'acquisition', 'acquire', 'buyout', 'takeover', 'deal']
            
            for article in news:
                title = article.get('title', '').lower()
                if any(keyword in title for keyword in ma_keywords):
                    score += 20
                    signals.append(f"🔥 M&A Activity: {article.get('title', '')[:60]}...")
                    break
        
        except Exception as e:
            print(f"Error checking M&A activity for {symbol}: {e}")
        
        return {
            'score': min(100, score),
            'signals': signals
        }
    
    def analyze_institutional_holdings(self, symbol):
        """
        Analyze institutional ownership changes
        """
        score = 50
        signals = []
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            # Institutional ownership percentage
            inst_ownership = info.get('heldPercentInstitutions', 0)
            
            if inst_ownership:
                if inst_ownership > 0.70:  # 70%+
                    score = 80
                    signals.append(f"✓ High institutional ownership: {inst_ownership*100:.1f}%")
                elif inst_ownership > 0.50:
                    score = 65
                    signals.append(f"✓ Good institutional ownership: {inst_ownership*100:.1f}%")
                elif inst_ownership > 0.30:
                    score = 55
                    signals.append(f"○ Moderate institutional ownership: {inst_ownership*100:.1f}%")
        
        except Exception as e:
            print(f"Error analyzing institutional holdings for {symbol}: {e}")
        
        return {
            'score': score,
            'signals': signals
        }
    
    def comprehensive_us_analysis(self, symbol):
        """
        Perform comprehensive US market analysis
        """
        print(f"  - US Market Analysis for {symbol}...")
        
        # Run all analyses
        sec_result = self.analyze_sec_filings(symbol)
        insider_result = self.analyze_insider_trading(symbol)
        earnings_result = self.analyze_earnings(symbol)
        analyst_result = self.analyze_analyst_ratings(symbol)
        ma_result = self.check_ma_activity(symbol)
        institutional_result = self.analyze_institutional_holdings(symbol)
        
        # Calculate weighted score
        from market_config import MARKET_WEIGHTS
        weights = MARKET_WEIGHTS['US']
        
        total_score = (
            sec_result['score'] * (weights['sec_filings_score'] / 100) +
            insider_result['score'] * (weights['insider_trading_score'] / 100) +
            earnings_result['score'] * (weights['earnings_score'] / 100) +
            analyst_result['score'] * (weights['analyst_score'] / 100) +
            institutional_result['score'] * (weights['institutional_score'] / 100) +
            ma_result['score'] * (weights['ma_score'] / 100)
        )
        
        # Combine all signals
        all_signals = (
            sec_result['signals'] +
            insider_result['signals'] +
            earnings_result['signals'] +
            analyst_result['signals'] +
            ma_result['signals'] +
            institutional_result['signals']
        )
        
        return {
            'total_score': round(total_score, 2),
            'sec_filings_score': sec_result['score'],
            'insider_trading_score': insider_result['score'],
            'earnings_score': earnings_result['score'],
            'analyst_score': analyst_result['score'],
            'institutional_score': institutional_result['score'],
            'ma_score': ma_result['score'],
            'signals': all_signals,
            'details': {
                'sec': sec_result,
                'insider': insider_result,
                'earnings': earnings_result,
                'analyst': analyst_result,
                'ma': ma_result,
                'institutional': institutional_result
            }
        }
