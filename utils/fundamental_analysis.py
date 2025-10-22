"""
Fundamental Analysis Module
Analyzes company fundamentals and financial health
"""
import pandas as pd
import numpy as np


class FundamentalAnalyzer:
    def __init__(self):
        pass
    
    def analyze_fundamentals(self, fundamental_data):
        """
        Analyze fundamental metrics and return a score
        """
        if not fundamental_data:
            return {'score': 50, 'details': {}, 'signals': []}
        
        score = 0
        max_score = 100
        signals = []
        details = {}
        
        # PE Ratio Analysis (15 points)
        pe_ratio = fundamental_data.get('pe_ratio', 0)
        if pe_ratio > 0:
            if pe_ratio < 15:
                score += 15
                signals.append('✓ Low PE Ratio - Undervalued')
                details['pe_status'] = 'Undervalued'
            elif pe_ratio < 25:
                score += 10
                signals.append('○ Moderate PE Ratio')
                details['pe_status'] = 'Fair Value'
            elif pe_ratio < 40:
                score += 5
                signals.append('○ High PE Ratio')
                details['pe_status'] = 'Slightly Overvalued'
            else:
                signals.append('✗ Very High PE Ratio - Overvalued')
                details['pe_status'] = 'Overvalued'
        
        # PB Ratio Analysis (10 points)
        pb_ratio = fundamental_data.get('pb_ratio', 0)
        if pb_ratio > 0:
            if pb_ratio < 1:
                score += 10
                signals.append('✓ PB < 1 - Trading below book value')
                details['pb_status'] = 'Undervalued'
            elif pb_ratio < 3:
                score += 7
                signals.append('○ Moderate PB Ratio')
                details['pb_status'] = 'Fair Value'
            else:
                score += 3
                signals.append('○ High PB Ratio')
                details['pb_status'] = 'Premium Valuation'
        
        # ROE Analysis (15 points)
        roe = fundamental_data.get('roe', 0)
        if roe > 0:
            if roe > 0.20:  # 20%+
                score += 15
                signals.append('✓ Excellent ROE > 20%')
                details['roe_status'] = 'Excellent'
            elif roe > 0.15:  # 15-20%
                score += 12
                signals.append('✓ Good ROE > 15%')
                details['roe_status'] = 'Good'
            elif roe > 0.10:  # 10-15%
                score += 8
                signals.append('○ Average ROE > 10%')
                details['roe_status'] = 'Average'
            else:
                score += 3
                signals.append('✗ Low ROE < 10%')
                details['roe_status'] = 'Poor'
        
        # Debt to Equity Analysis (15 points)
        debt_to_equity = fundamental_data.get('debt_to_equity', 0)
        if debt_to_equity >= 0:
            if debt_to_equity < 0.5:
                score += 15
                signals.append('✓ Low Debt - Strong Balance Sheet')
                details['debt_status'] = 'Low Debt'
            elif debt_to_equity < 1:
                score += 10
                signals.append('○ Moderate Debt')
                details['debt_status'] = 'Moderate Debt'
            elif debt_to_equity < 2:
                score += 5
                signals.append('○ High Debt')
                details['debt_status'] = 'High Debt'
            else:
                signals.append('✗ Very High Debt - Risky')
                details['debt_status'] = 'Very High Debt'
        
        # Profit Margin Analysis (10 points)
        profit_margin = fundamental_data.get('profit_margin', 0)
        if profit_margin > 0:
            if profit_margin > 0.15:  # 15%+
                score += 10
                signals.append('✓ High Profit Margin > 15%')
                details['margin_status'] = 'High'
            elif profit_margin > 0.10:  # 10-15%
                score += 7
                signals.append('○ Good Profit Margin > 10%')
                details['margin_status'] = 'Good'
            elif profit_margin > 0.05:  # 5-10%
                score += 4
                signals.append('○ Average Profit Margin')
                details['margin_status'] = 'Average'
            else:
                score += 2
                signals.append('✗ Low Profit Margin')
                details['margin_status'] = 'Low'
        
        # Revenue Growth Analysis (15 points)
        revenue_growth = fundamental_data.get('revenue_growth', 0)
        if revenue_growth != 0:
            if revenue_growth > 0.20:  # 20%+
                score += 15
                signals.append('✓ Strong Revenue Growth > 20%')
                details['growth_status'] = 'Strong Growth'
            elif revenue_growth > 0.10:  # 10-20%
                score += 12
                signals.append('✓ Good Revenue Growth > 10%')
                details['growth_status'] = 'Good Growth'
            elif revenue_growth > 0:  # Positive
                score += 8
                signals.append('○ Positive Revenue Growth')
                details['growth_status'] = 'Moderate Growth'
            else:
                score += 2
                signals.append('✗ Negative Revenue Growth')
                details['growth_status'] = 'Declining'
        
        # Earnings Growth Analysis (10 points)
        earnings_growth = fundamental_data.get('earnings_growth', 0)
        if earnings_growth != 0:
            if earnings_growth > 0.20:
                score += 10
                signals.append('✓ Strong Earnings Growth')
            elif earnings_growth > 0.10:
                score += 7
                signals.append('○ Good Earnings Growth')
            elif earnings_growth > 0:
                score += 4
                signals.append('○ Positive Earnings Growth')
            else:
                signals.append('✗ Negative Earnings Growth')
        
        # Dividend Yield (5 points)
        dividend_yield = fundamental_data.get('dividend_yield', 0)
        if dividend_yield > 0:
            if dividend_yield > 0.03:  # 3%+
                score += 5
                signals.append('✓ Good Dividend Yield')
            elif dividend_yield > 0.01:  # 1-3%
                score += 3
                signals.append('○ Moderate Dividend')
        
        # Market Cap consideration (5 points)
        market_cap = fundamental_data.get('market_cap', 0)
        if market_cap > 0:
            if market_cap > 100000000000:  # 1000 Cr+
                score += 5
                details['cap_category'] = 'Large Cap'
            elif market_cap > 50000000000:  # 500 Cr+
                score += 4
                details['cap_category'] = 'Mid Cap'
            else:
                score += 2
                details['cap_category'] = 'Small Cap'
        
        # Normalize score to 0-100
        final_score = (score / max_score) * 100
        
        return {
            'score': round(final_score, 2),
            'details': details,
            'signals': signals,
            'raw_metrics': fundamental_data
        }
    
    def calculate_intrinsic_value(self, fundamental_data, current_price):
        """
        Calculate intrinsic value using simplified DCF
        """
        try:
            # Simplified Graham Number calculation
            eps = fundamental_data.get('earnings_per_share', 0)
            book_value = fundamental_data.get('book_value_per_share', 0)
            
            if eps > 0 and book_value > 0:
                intrinsic_value = (22.5 * eps * book_value) ** 0.5
                
                margin_of_safety = ((intrinsic_value - current_price) / intrinsic_value) * 100
                
                return {
                    'intrinsic_value': round(intrinsic_value, 2),
                    'current_price': current_price,
                    'margin_of_safety': round(margin_of_safety, 2),
                    'recommendation': 'BUY' if margin_of_safety > 20 else ('HOLD' if margin_of_safety > 0 else 'SELL')
                }
        except:
            pass
        
        return None
    
    def assess_financial_health(self, fundamental_data):
        """
        Assess overall financial health
        """
        health_score = 0
        max_score = 100
        
        # Profitability (30 points)
        roe = fundamental_data.get('roe', 0)
        profit_margin = fundamental_data.get('profit_margin', 0)
        
        if roe > 0.15:
            health_score += 15
        elif roe > 0.10:
            health_score += 10
        
        if profit_margin > 0.10:
            health_score += 15
        elif profit_margin > 0.05:
            health_score += 10
        
        # Solvency (30 points)
        debt_to_equity = fundamental_data.get('debt_to_equity', 0)
        
        if debt_to_equity < 0.5:
            health_score += 30
        elif debt_to_equity < 1:
            health_score += 20
        elif debt_to_equity < 2:
            health_score += 10
        
        # Growth (20 points)
        revenue_growth = fundamental_data.get('revenue_growth', 0)
        earnings_growth = fundamental_data.get('earnings_growth', 0)
        
        if revenue_growth > 0.15:
            health_score += 10
        elif revenue_growth > 0:
            health_score += 5
        
        if earnings_growth > 0.15:
            health_score += 10
        elif earnings_growth > 0:
            health_score += 5
        
        # Valuation (20 points)
        pe_ratio = fundamental_data.get('pe_ratio', 0)
        pb_ratio = fundamental_data.get('pb_ratio', 0)
        
        if 0 < pe_ratio < 20:
            health_score += 10
        elif 0 < pe_ratio < 30:
            health_score += 5
        
        if 0 < pb_ratio < 2:
            health_score += 10
        elif 0 < pb_ratio < 4:
            health_score += 5
        
        final_health_score = (health_score / max_score) * 100
        
        if final_health_score >= 70:
            health_status = 'EXCELLENT'
        elif final_health_score >= 50:
            health_status = 'GOOD'
        elif final_health_score >= 30:
            health_status = 'AVERAGE'
        else:
            health_status = 'POOR'
        
        return {
            'health_score': round(final_health_score, 2),
            'health_status': health_status
        }
