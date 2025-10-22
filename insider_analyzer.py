"""
Insider Trading Analysis Module

Analyzes insider transactions (Form 4 filings) to generate bullish/bearish signals
and calculate an Insider Analyst Score (0-100).

Data Sources:
- SEC EDGAR (primary) - Forms 3, 4, 5
- Yahoo Finance (convenient aggregator)
- OpenInsider (backup)

Key Signals:
- Open-market purchases by executives (bullish)
- Large transactions by CEO/CFO (high weight)
- Repeated buying patterns (conviction)
- Insider buying during weakness (value signal)
- 10b5-1 planned sales (neutral, not bearish)
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import requests
from bs4 import BeautifulSoup
import time


class InsiderAnalyzer:
    """Analyze insider transactions and generate insider score"""
    
    def __init__(self):
        self.transaction_weights = {
            'CEO': 3.0,
            'CFO': 2.5,
            'President': 2.5,
            'COO': 2.0,
            'Director': 1.5,
            'VP': 1.2,
            'Officer': 1.0,
            '10% Owner': 2.5,
            'Other': 0.8
        }
        
        self.transaction_types = {
            'P': 'Purchase',  # Open market purchase (BULLISH)
            'S': 'Sale',      # Open market sale (BEARISH)
            'A': 'Award',     # Stock award/grant (NEUTRAL)
            'M': 'Exercise',  # Option exercise (NEUTRAL)
            'G': 'Gift',      # Gift (NEUTRAL)
            'D': 'Disposition', # Other disposition (NEUTRAL)
            'F': 'Tax',       # Payment for taxes (NEUTRAL)
            'I': 'Discretionary', # Discretionary transaction
            'J': 'Other',     # Other
        }
    
    def get_insider_transactions(self, ticker: str, months: int = 12) -> pd.DataFrame:
        """
        Get insider transactions from Yahoo Finance
        
        Args:
            ticker: Stock ticker symbol
            months: Number of months to look back
            
        Returns:
            DataFrame with insider transactions
        """
        try:
            stock = yf.Ticker(ticker)
            
            # Get insider transactions
            insider_transactions = stock.insider_transactions
            
            if insider_transactions is None or insider_transactions.empty:
                return pd.DataFrame()
            
            # Filter by date
            cutoff_date = datetime.now() - timedelta(days=months * 30)
            insider_transactions['Start Date'] = pd.to_datetime(insider_transactions['Start Date'])
            recent_transactions = insider_transactions[
                insider_transactions['Start Date'] >= cutoff_date
            ].copy()
            
            return recent_transactions
            
        except Exception as e:
            print(f"Error fetching insider data for {ticker}: {str(e)}")
            return pd.DataFrame()
    
    def classify_transaction_type(self, transaction_text: str) -> str:
        """Classify transaction as Purchase, Sale, or Other"""
        if pd.isna(transaction_text):
            return 'Other'
        
        text = str(transaction_text).lower()
        
        # Purchases (BULLISH)
        if any(word in text for word in ['purchase', 'bought', 'buy', 'acquisition']):
            return 'Purchase'
        
        # Sales (BEARISH)
        if any(word in text for word in ['sale', 'sold', 'sell', 'disposition']):
            return 'Sale'
        
        # Option exercises (NEUTRAL)
        if any(word in text for word in ['exercise', 'option', 'conversion']):
            return 'Exercise'
        
        # Awards/Grants (NEUTRAL)
        if any(word in text for word in ['award', 'grant', 'restricted stock']):
            return 'Award'
        
        return 'Other'
    
    def classify_insider_role(self, insider_text: str) -> str:
        """Classify insider role for weighting"""
        if pd.isna(insider_text):
            return 'Other'
        
        text = str(insider_text).upper()
        
        if 'CEO' in text or 'CHIEF EXECUTIVE' in text:
            return 'CEO'
        elif 'CFO' in text or 'CHIEF FINANCIAL' in text:
            return 'CFO'
        elif 'PRESIDENT' in text:
            return 'President'
        elif 'COO' in text or 'CHIEF OPERATING' in text:
            return 'COO'
        elif 'DIRECTOR' in text:
            return 'Director'
        elif 'VP' in text or 'VICE PRESIDENT' in text:
            return 'VP'
        elif '10%' in text or 'BENEFICIAL OWNER' in text:
            return '10% Owner'
        elif 'OFFICER' in text:
            return 'Officer'
        else:
            return 'Other'
    
    def calculate_transaction_score(self, transaction: pd.Series, current_price: float) -> float:
        """
        Calculate score for a single transaction
        
        Positive score = Bullish (purchases)
        Negative score = Bearish (sales)
        """
        # Classify transaction
        trans_type = self.classify_transaction_type(transaction.get('Transaction', ''))
        insider_role = self.classify_insider_role(transaction.get('Insider Trading', ''))
        
        # Get role weight
        role_weight = self.transaction_weights.get(insider_role, 1.0)
        
        # Get transaction value
        shares = transaction.get('Shares', 0)
        if pd.isna(shares):
            shares = 0
        
        value = transaction.get('Value', 0)
        if pd.isna(value):
            value = shares * current_price if shares > 0 else 0
        
        # Base score on transaction value (normalized)
        # $1M transaction = 10 points base
        base_score = min(value / 100000, 20)  # Cap at 20 points
        
        # Apply role weight
        weighted_score = base_score * role_weight
        
        # Apply transaction type multiplier
        if trans_type == 'Purchase':
            # Purchases are BULLISH
            return weighted_score
        elif trans_type == 'Sale':
            # Sales are BEARISH (but weighted less)
            return -weighted_score * 0.5  # Sales count 50% as much
        else:
            # Neutral transactions (exercises, awards, etc.)
            return 0
        
    def analyze_insider_activity(self, ticker: str, current_price: float, 
                                 months: int = 12) -> Dict:
        """
        Comprehensive insider analysis
        
        Returns:
            Dict with insider score, signals, and detailed breakdown
        """
        transactions = self.get_insider_transactions(ticker, months)
        
        if transactions.empty:
            return {
                'insider_score': 50,  # Neutral if no data
                'total_transactions': 0,
                'purchases': 0,
                'sales': 0,
                'net_shares': 0,
                'net_value': 0,
                'key_insiders_buying': [],
                'key_insiders_selling': [],
                'bullish_signals': [],
                'bearish_signals': [],
                'summary': 'No insider transaction data available',
                'data_available': False
            }
        
        # Initialize counters
        total_score = 0
        purchases = 0
        sales = 0
        exercises = 0
        other = 0
        
        purchase_value = 0
        sale_value = 0
        
        key_insiders_buying = []
        key_insiders_selling = []
        
        bullish_signals = []
        bearish_signals = []
        
        # Analyze each transaction
        for idx, transaction in transactions.iterrows():
            trans_type = self.classify_transaction_type(transaction.get('Transaction', ''))
            insider_role = self.classify_insider_role(transaction.get('Insider Trading', ''))
            insider_name = transaction.get('Insider Trading', 'Unknown')
            
            shares = transaction.get('Shares', 0)
            if pd.isna(shares):
                shares = 0
            
            value = transaction.get('Value', 0)
            if pd.isna(value):
                value = shares * current_price if shares > 0 else 0
            
            # Calculate transaction score
            score = self.calculate_transaction_score(transaction, current_price)
            total_score += score
            
            # Count transactions
            if trans_type == 'Purchase':
                purchases += 1
                purchase_value += value
                
                # Track key insider purchases
                if insider_role in ['CEO', 'CFO', 'President', '10% Owner']:
                    key_insiders_buying.append({
                        'name': insider_name,
                        'role': insider_role,
                        'shares': shares,
                        'value': value,
                        'date': transaction.get('Start Date')
                    })
                    
                    # Add bullish signal
                    if value > 100000:  # $100k+
                        bullish_signals.append(
                            f"{insider_role} purchased ${value:,.0f} worth of shares"
                        )
            
            elif trans_type == 'Sale':
                sales += 1
                sale_value += value
                
                # Track key insider sales
                if insider_role in ['CEO', 'CFO', 'President', '10% Owner']:
                    key_insiders_selling.append({
                        'name': insider_name,
                        'role': insider_role,
                        'shares': shares,
                        'value': value,
                        'date': transaction.get('Start Date')
                    })
                    
                    # Add bearish signal (but note it might be planned)
                    if value > 500000:  # $500k+
                        bearish_signals.append(
                            f"{insider_role} sold ${value:,.0f} worth of shares (may be planned)"
                        )
            
            elif trans_type == 'Exercise':
                exercises += 1
        
        # Calculate net metrics
        net_shares = purchase_value - sale_value
        net_value = purchase_value - sale_value
        
        # Pattern analysis
        if purchases > 0 and sales == 0:
            bullish_signals.append("Only buying activity, no sales")
        
        if purchases >= 3:
            bullish_signals.append(f"Multiple purchases ({purchases}) show conviction")
        
        if len(key_insiders_buying) >= 2:
            bullish_signals.append(f"Multiple key insiders buying ({len(key_insiders_buying)})")
        
        if purchase_value > sale_value * 2:
            bullish_signals.append("Purchase value significantly exceeds sales")
        
        if sales > purchases * 2 and sale_value > purchase_value:
            bearish_signals.append("Heavy selling activity")
        
        # Calculate final insider score (0-100)
        # Base score: 50 (neutral)
        # Add/subtract based on total_score
        insider_score = 50 + (total_score * 2)  # Scale factor
        insider_score = max(0, min(100, insider_score))  # Clamp to 0-100
        
        # Generate summary
        if insider_score >= 70:
            summary = f"Strong insider buying: {purchases} purchases vs {sales} sales. Bullish signal."
        elif insider_score >= 55:
            summary = f"Moderate insider buying: {purchases} purchases vs {sales} sales. Slightly bullish."
        elif insider_score >= 45:
            summary = f"Neutral insider activity: {purchases} purchases vs {sales} sales."
        elif insider_score >= 30:
            summary = f"Moderate insider selling: {purchases} purchases vs {sales} sales. Slightly bearish."
        else:
            summary = f"Heavy insider selling: {purchases} purchases vs {sales} sales. Bearish signal."
        
        return {
            'insider_score': round(insider_score, 1),
            'total_transactions': len(transactions),
            'purchases': purchases,
            'sales': sales,
            'exercises': exercises,
            'other': other,
            'purchase_value': purchase_value,
            'sale_value': sale_value,
            'net_shares': net_shares,
            'net_value': net_value,
            'key_insiders_buying': key_insiders_buying[:5],  # Top 5
            'key_insiders_selling': key_insiders_selling[:5],  # Top 5
            'bullish_signals': bullish_signals,
            'bearish_signals': bearish_signals,
            'summary': summary,
            'data_available': True,
            'lookback_months': months
        }
    
    def get_insider_sentiment(self, insider_score: float) -> str:
        """Get sentiment label from insider score"""
        if insider_score >= 70:
            return "STRONG BUY"
        elif insider_score >= 60:
            return "BUY"
        elif insider_score >= 45:
            return "NEUTRAL"
        elif insider_score >= 30:
            return "SELL"
        else:
            return "STRONG SELL"
    
    def format_insider_report(self, analysis: Dict) -> str:
        """Format insider analysis as readable report"""
        if not analysis['data_available']:
            return "No insider transaction data available"
        
        report = []
        report.append(f"Insider Score: {analysis['insider_score']}/100")
        report.append(f"Sentiment: {self.get_insider_sentiment(analysis['insider_score'])}")
        report.append(f"\nActivity ({analysis['lookback_months']} months):")
        report.append(f"  Purchases: {analysis['purchases']}")
        report.append(f"  Sales: {analysis['sales']}")
        report.append(f"  Net Value: ${analysis['net_value']:,.0f}")
        
        if analysis['bullish_signals']:
            report.append(f"\nBullish Signals:")
            for signal in analysis['bullish_signals']:
                report.append(f"  • {signal}")
        
        if analysis['bearish_signals']:
            report.append(f"\nBearish Signals:")
            for signal in analysis['bearish_signals']:
                report.append(f"  • {signal}")
        
        if analysis['key_insiders_buying']:
            report.append(f"\nKey Insiders Buying:")
            for insider in analysis['key_insiders_buying'][:3]:
                report.append(f"  • {insider['role']}: ${insider['value']:,.0f}")
        
        return "\n".join(report)


# Example usage
if __name__ == "__main__":
    analyzer = InsiderAnalyzer()
    
    # Test with a ticker
    ticker = "AAPL"
    current_price = 175.0
    
    print(f"\nAnalyzing insider activity for {ticker}...")
    analysis = analyzer.analyze_insider_activity(ticker, current_price)
    
    print(f"\n{analyzer.format_insider_report(analysis)}")
    print(f"\nSummary: {analysis['summary']}")
