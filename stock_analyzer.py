"""
Main Stock Analyzer
Combines all analysis modules to generate stock recommendations
"""
import pandas as pd
import numpy as np
from datetime import datetime
import config
from database import StockDatabase
from utils.stock_data import StockDataFetcher
from utils.technical_analysis import TechnicalAnalyzer
from utils.sentiment_analysis import SentimentAnalyzer
from utils.news_scraper import NewsScraper
from utils.fundamental_analysis import FundamentalAnalyzer


class StockAnalyzer:
    def __init__(self):
        self.db = StockDatabase()
        self.data_fetcher = StockDataFetcher()
        self.technical_analyzer = TechnicalAnalyzer()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.news_scraper = NewsScraper()
        self.fundamental_analyzer = FundamentalAnalyzer()
    
    def analyze_stock(self, symbol, company_name):
        """
        Perform complete analysis on a single stock
        """
        print(f"Analyzing {symbol} - {company_name}...")
        
        try:
            # Get stock info
            stock_info = self.data_fetcher.get_stock_info(symbol)
            if not stock_info:
                return None
            
            current_price = stock_info['current_price']
            
            # Skip if price is 0 or invalid
            if current_price <= 0:
                return None
            
            # 1. Technical Analysis (Multi-timeframe)
            print(f"  - Technical analysis...")
            data_15m = self.data_fetcher.get_intraday_data(symbol, interval='15m', period='5d')
            data_1h = self.data_fetcher.get_intraday_data(symbol, interval='1h', period='1mo')
            data_daily = self.data_fetcher.get_daily_data(symbol, period='1y')
            
            multi_tf_analysis = self.technical_analyzer.multi_timeframe_analysis(
                data_15m, data_1h, data_daily
            )
            
            technical_score = self.technical_analyzer.calculate_technical_score(multi_tf_analysis)
            
            # Calculate expected return from daily data
            expected_return = self.technical_analyzer.calculate_expected_return(data_daily, days=7)
            
            # Get volatility for targets/stoploss
            volatility_data = multi_tf_analysis.get('daily', {}).get('volatility', {})
            atr = volatility_data.get('atr', current_price * 0.02)  # Default 2% if not available
            
            # Calculate targets and stop loss
            targets = self.technical_analyzer.calculate_targets_and_stoploss(
                current_price, data_daily, atr
            )
            
            # 2. Fundamental Analysis
            print(f"  - Fundamental analysis...")
            fundamental_data = self.data_fetcher.get_fundamental_data(symbol)
            fundamental_result = self.fundamental_analyzer.analyze_fundamentals(fundamental_data)
            fundamental_score = fundamental_result['score']
            
            # 3. News Analysis
            print(f"  - News analysis...")
            news_articles = self.news_scraper.get_all_news(symbol, days=7)
            news_result = self.news_scraper.calculate_news_score(news_articles, self.sentiment_analyzer)
            news_score = news_result['score']
            
            # 4. Sentiment Analysis
            print(f"  - Sentiment analysis...")
            # Twitter sentiment
            tweets = self.news_scraper.get_twitter_posts(symbol, limit=50)
            twitter_sentiment = self.sentiment_analyzer.analyze_twitter_sentiment(symbol, tweets)
            
            # News sentiment
            news_sentiment = self.sentiment_analyzer.analyze_news_sentiment(news_articles)
            
            # Combined sentiment
            combined_sentiment = self.sentiment_analyzer.calculate_sentiment_score(
                twitter_sentiment, news_sentiment
            )
            sentiment_score = combined_sentiment['score']
            
            # 5. Volume Analysis
            print(f"  - Volume analysis...")
            volume_score = self.calculate_volume_score(data_daily)
            
            # 6. Momentum Score
            momentum_data = multi_tf_analysis.get('daily', {}).get('momentum', {})
            momentum_score = momentum_data.get('momentum', 50)
            
            # 7. Calculate Total Score
            total_score = self.calculate_total_score(
                technical_score, sentiment_score, news_score,
                fundamental_score, volume_score, momentum_score
            )
            
            # 8. Calculate Risk Score
            risk_score = self.calculate_risk_score(
                volatility_data, fundamental_data, sentiment_score
            )
            
            # 9. Determine Recommendation
            recommendation = self.get_recommendation(total_score, risk_score)
            
            # 10. Determine Trading Horizon
            trading_horizon = self.determine_trading_horizon(
                expected_return, volatility_data, multi_tf_analysis
            )
            
            # 11. Generate Explanation
            explanation = self.get_recommendation_explanation(
                total_score, risk_score, trading_horizon,
                technical_score, sentiment_score, fundamental_score
            )
            
            # Compile results
            analysis_result = {
                'symbol': symbol,
                'company_name': company_name,
                'current_price': current_price,
                'technical_score': round(technical_score, 2),
                'sentiment_score': round(sentiment_score, 2),
                'news_score': round(news_score, 2),
                'fundamental_score': round(fundamental_score, 2),
                'volume_score': round(volume_score, 2),
                'momentum_score': round(momentum_score, 2),
                'total_score': round(total_score, 2),
                'risk_score': round(risk_score, 2),
                'recommendation': recommendation,
                'trading_horizon': trading_horizon,
                'target_1': targets['target_1'],
                'target_2': targets['target_2'],
                'target_3': targets['target_3'],
                'stop_loss': targets['stop_loss'],
                'expected_return': round(expected_return, 2),
                'explanation': explanation,
                'details': {
                    'technical': multi_tf_analysis,
                    'fundamental': fundamental_result,
                    'news': news_result,
                    'sentiment': combined_sentiment,
                    'volatility': volatility_data,
                    'risk_reward': targets.get('risk_reward_ratio', 0)
                }
            }
            
            # Save to database
            self.db.save_analysis(analysis_result)
            
            print(f"  ✓ Analysis complete - Score: {total_score:.2f}")
            
            return analysis_result
            
        except Exception as e:
            print(f"  ✗ Error analyzing {symbol}: {str(e)}")
            return None
    
    def calculate_volume_score(self, df):
        """
        Calculate volume score based on recent volume trends
        """
        if df.empty or len(df) < 20:
            return 50
        
        try:
            recent_volume = df['Volume'].tail(5).mean()
            avg_volume = df['Volume'].tail(20).mean()
            
            if avg_volume == 0:
                return 50
            
            volume_ratio = recent_volume / avg_volume
            
            # Score based on volume increase
            if volume_ratio > 1.5:
                return 90
            elif volume_ratio > 1.2:
                return 75
            elif volume_ratio > 1.0:
                return 60
            elif volume_ratio > 0.8:
                return 45
            else:
                return 30
        except:
            return 50
    
    def calculate_total_score(self, technical, sentiment, news, fundamental, volume, momentum):
        """
        Calculate weighted total score
        """
        weights = config.WEIGHTS
        
        total = (
            technical * (weights['technical_score'] / 100) +
            sentiment * (weights['sentiment_score'] / 100) +
            news * (weights['news_score'] / 100) +
            fundamental * (weights['fundamental_score'] / 100) +
            volume * (weights['volume_score'] / 100) +
            momentum * (weights['momentum_score'] / 100)
        )
        
        return total
    
    def calculate_risk_score(self, volatility_data, fundamental_data, sentiment_score):
        """
        Calculate risk score (0-100, higher = more risky)
        """
        risk = 0
        
        # Volatility risk (40 points)
        volatility = volatility_data.get('volatility', 20)
        if volatility > 50:
            risk += 40
        elif volatility > 30:
            risk += 30
        elif volatility > 20:
            risk += 20
        else:
            risk += 10
        
        # Debt risk (30 points)
        debt_to_equity = fundamental_data.get('debt_to_equity', 0)
        if debt_to_equity > 2:
            risk += 30
        elif debt_to_equity > 1:
            risk += 20
        elif debt_to_equity > 0.5:
            risk += 10
        else:
            risk += 5
        
        # Sentiment risk (20 points)
        if sentiment_score < 40:
            risk += 20
        elif sentiment_score < 50:
            risk += 15
        elif sentiment_score < 60:
            risk += 10
        else:
            risk += 5
        
        # Beta risk (10 points)
        beta = fundamental_data.get('beta', 1)
        if beta > 1.5:
            risk += 10
        elif beta > 1.2:
            risk += 7
        elif beta > 1:
            risk += 5
        else:
            risk += 2
        
        return min(100, risk)
    
    def get_recommendation(self, total_score, risk_score):
        """
        Get BUY/HOLD/SELL recommendation
        """
        if total_score >= 70 and risk_score < 60:
            return 'BUY'
        elif total_score >= 60 and risk_score < 70:
            return 'BUY'
        elif total_score >= 50:
            return 'HOLD'
        elif total_score >= 40:
            return 'HOLD'
        else:
            return 'SELL'
    
    def get_recommendation_explanation(self, total_score, risk_score, trading_horizon, 
                                      technical_score, sentiment_score, fundamental_score):
        """
        Generate detailed explanation for the recommendation
        """
        recommendation = self.get_recommendation(total_score, risk_score)
        
        # Timing estimates based on trading horizon
        timing_map = {
            'DAY_TRADE': '1 day',
            'SWING_TRADE': '3-7 days',
            'SHORT_TERM': '2-4 weeks',
            'LONG_TERM': '2-3 months'
        }
        expected_timing = timing_map.get(trading_horizon, '1-2 weeks')
        
        reasons = []
        
        if recommendation == 'BUY':
            reasons.append(f"✓ Strong overall score of {total_score:.1f}/100")
            if risk_score < 40:
                reasons.append(f"✓ Low risk score ({risk_score:.1f}) indicates stable investment")
            elif risk_score < 60:
                reasons.append(f"✓ Moderate risk ({risk_score:.1f}) with good upside potential")
            
            if technical_score >= 70:
                reasons.append(f"✓ Strong technical signals ({technical_score:.1f}/100)")
            if sentiment_score >= 65:
                reasons.append(f"✓ Positive market sentiment ({sentiment_score:.1f}/100)")
            if fundamental_score >= 65:
                reasons.append(f"✓ Solid fundamentals ({fundamental_score:.1f}/100)")
            
            explanation = f"**BUY Signal:** This stock shows strong potential for gains within {expected_timing}.\n\n"
            explanation += "**Reasons:**\n" + "\n".join(reasons)
            explanation += f"\n\n**Expected Move:** Price appreciation likely within {expected_timing} based on {trading_horizon.replace('_', ' ').title()} setup."
            
        elif recommendation == 'HOLD':
            if total_score >= 55:
                reasons.append(f"○ Decent score ({total_score:.1f}/100) but not strong enough for immediate buy")
            else:
                reasons.append(f"○ Moderate score ({total_score:.1f}/100) suggests waiting for better setup")
            
            if risk_score >= 60:
                reasons.append(f"⚠ Higher risk level ({risk_score:.1f}) - caution advised")
            
            if technical_score < 60:
                reasons.append(f"○ Technical indicators need improvement ({technical_score:.1f}/100)")
            if sentiment_score < 55:
                reasons.append(f"○ Mixed market sentiment ({sentiment_score:.1f}/100)")
            
            explanation = f"**HOLD Signal:** Wait for better entry opportunity or stronger confirmation.\n\n"
            explanation += "**Reasons:**\n" + "\n".join(reasons)
            explanation += f"\n\n**When to Reconsider:** Monitor for improvement in technical setup or sentiment. "
            explanation += f"If score improves above 65 or risk drops below 50, it could become a BUY. "
            explanation += f"Potential move may take {expected_timing} or longer."
            
        else:  # SELL
            reasons.append(f"✗ Low overall score ({total_score:.1f}/100)")
            if risk_score >= 70:
                reasons.append(f"✗ High risk ({risk_score:.1f}) - significant downside potential")
            if technical_score < 45:
                reasons.append(f"✗ Weak technical setup ({technical_score:.1f}/100)")
            if sentiment_score < 45:
                reasons.append(f"✗ Negative sentiment ({sentiment_score:.1f}/100)")
            if fundamental_score < 45:
                reasons.append(f"✗ Weak fundamentals ({fundamental_score:.1f}/100)")
            
            explanation = f"**SELL/AVOID Signal:** This stock shows weakness and high risk.\n\n"
            explanation += "**Reasons:**\n" + "\n".join(reasons)
            explanation += f"\n\n**Recommendation:** Avoid new positions or consider exiting existing ones. "
            explanation += f"Look for better opportunities with higher scores and lower risk."
        
        return explanation
    
    def determine_trading_horizon(self, expected_return, volatility_data, multi_tf_analysis):
        """
        Determine if stock is suitable for day trading, swing trading, or long term
        """
        # Check alignment across timeframes
        daily_trend = multi_tf_analysis.get('daily', {}).get('trend', {}).get('trend', 'NEUTRAL')
        hourly_trend = multi_tf_analysis.get('1hour', {}).get('trend', {}).get('trend', 'NEUTRAL')
        
        volatility = volatility_data.get('volatility', 20)
        
        # High volatility + short-term trend = Day trade
        if volatility > 40 and hourly_trend == 'BULLISH':
            return 'DAY_TRADE'
        
        # Medium volatility + aligned trends = Swing trade (1 week - preferred)
        elif volatility > 20 and daily_trend == hourly_trend and daily_trend == 'BULLISH':
            return 'SWING_TRADE'
        
        # Low volatility + strong fundamentals = Short/Long term
        elif volatility < 20 and daily_trend == 'BULLISH':
            return 'SHORT_TERM'
        
        # Default to swing trade (1 week) as per user preference
        return 'SWING_TRADE'
    
    def scan_and_analyze_all_stocks(self):
        """
        Scan all stocks under 500 INR and analyze them
        """
        print("=" * 60)
        print("INDIAN STOCK ANALYZER - Daily Scan")
        print("=" * 60)
        
        # Get filtered stocks
        print("\nFiltering stocks under ₹500...")
        filtered_stocks = self.data_fetcher.filter_stocks_by_price(config.MAX_STOCK_PRICE)
        
        print(f"Found {len(filtered_stocks)} stocks under ₹{config.MAX_STOCK_PRICE}")
        
        # Analyze each stock
        results = []
        seen_symbols = set()
        
        for idx, row in filtered_stocks.iterrows():
            # Skip if we've already analyzed this symbol
            if row['symbol'] in seen_symbols:
                continue
            
            seen_symbols.add(row['symbol'])
            result = self.analyze_stock(row['symbol'], row['name'])
            if result and result['expected_return'] >= config.MIN_RETURN_THRESHOLD:
                results.append(result)
        
        # Convert to DataFrame and sort
        if results:
            df_results = pd.DataFrame(results)
            
            # Remove any duplicate symbols (safety check)
            df_results = df_results.drop_duplicates(subset=['symbol'], keep='first')
            
            # Sort by total score
            df_results = df_results.sort_values('total_score', ascending=False)
            
            # Get top recommendations
            top_recommendations = df_results.head(config.TOP_RECOMMENDATIONS)
            
            print("\n" + "=" * 60)
            print(f"TOP {config.TOP_RECOMMENDATIONS} STOCK RECOMMENDATIONS")
            print("=" * 60)
            
            return top_recommendations
        else:
            print("\nNo stocks found matching criteria")
            return pd.DataFrame()
    
    def get_latest_recommendations(self):
        """
        Get latest recommendations from database
        """
        return self.db.get_latest_analysis(limit=config.TOP_RECOMMENDATIONS)
