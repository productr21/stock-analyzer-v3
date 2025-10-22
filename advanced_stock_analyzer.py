"""
Advanced Multi-Market Stock Analyzer with Comprehensive Features
Supports: Technical Analysis, Sentiment, News, Fundamentals, Insider Trading, Candlestick Patterns
Includes: 2% minimum return filter, 1-3 month candlestick pattern analysis, aggregated recommendations
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import yfinance as yf
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

# Import analyzers from existing modules
try:
    from textblob import TextBlob
    TEXTBLOB_AVAILABLE = True
except ImportError:
    TEXTBLOB_AVAILABLE = False

try:
    import requests
    from bs4 import BeautifulSoup
    SCRAPING_AVAILABLE = True
except ImportError:
    SCRAPING_AVAILABLE = False


class CandlestickPatternAnalyzer:
    """Analyzes candlestick patterns over 1-3 month periods"""
    
    @staticmethod
    def identify_patterns(df: pd.DataFrame) -> Dict[str, any]:
        """Identify candlestick patterns in the data"""
        patterns = {
            'bullish_patterns': [],
            'bearish_patterns': [],
            'neutral_patterns': [],
            'pattern_score': 0,
            'trend': 'NEUTRAL',
            'pattern_strength': 0
        }
        
        if len(df) < 3:
            return patterns
        
        df = df.copy()
        df['body'] = abs(df['Close'] - df['Open'])
        df['upper_wick'] = df['High'] - df[['Open', 'Close']].max(axis=1)
        df['lower_wick'] = df[['Open', 'Close']].min(axis=1) - df['Low']
        df['range'] = df['High'] - df['Low']
        
        recent = df.tail(10)
        
        for i in range(2, len(recent)):
            curr = recent.iloc[i]
            prev = recent.iloc[i-1]
            prev2 = recent.iloc[i-2]
            
            # Bullish Engulfing
            if (prev['Close'] < prev['Open'] and curr['Close'] > curr['Open'] and
                curr['Close'] > prev['Open'] and curr['Open'] < prev['Close']):
                patterns['bullish_patterns'].append('Bullish Engulfing')
                patterns['pattern_score'] += 15
            
            # Bearish Engulfing
            if (prev['Close'] > prev['Open'] and curr['Close'] < curr['Open'] and
                curr['Close'] < prev['Open'] and curr['Open'] > prev['Close']):
                patterns['bearish_patterns'].append('Bearish Engulfing')
                patterns['pattern_score'] -= 15
            
            # Hammer (Bullish)
            if (curr['lower_wick'] > 2 * curr['body'] and
                curr['upper_wick'] < curr['body'] * 0.3 and
                curr['Close'] > curr['Open']):
                patterns['bullish_patterns'].append('Hammer')
                patterns['pattern_score'] += 10
            
            # Shooting Star (Bearish)
            if (curr['upper_wick'] > 2 * curr['body'] and
                curr['lower_wick'] < curr['body'] * 0.3 and
                curr['Close'] < curr['Open']):
                patterns['bearish_patterns'].append('Shooting Star')
                patterns['pattern_score'] -= 10
            
            # Morning Star (Bullish)
            if (prev2['Close'] < prev2['Open'] and
                abs(prev['Close'] - prev['Open']) < prev['range'] * 0.3 and
                curr['Close'] > curr['Open'] and
                curr['Close'] > (prev2['Open'] + prev2['Close']) / 2):
                patterns['bullish_patterns'].append('Morning Star')
                patterns['pattern_score'] += 20
            
            # Evening Star (Bearish)
            if (prev2['Close'] > prev2['Open'] and
                abs(prev['Close'] - prev['Open']) < prev['range'] * 0.3 and
                curr['Close'] < curr['Open'] and
                curr['Close'] < (prev2['Open'] + prev2['Close']) / 2):
                patterns['bearish_patterns'].append('Evening Star')
                patterns['pattern_score'] -= 20
            
            # Doji (Neutral)
            if abs(curr['Close'] - curr['Open']) < curr['range'] * 0.1:
                patterns['neutral_patterns'].append('Doji')
        
        if patterns['pattern_score'] > 15:
            patterns['trend'] = 'BULLISH'
            patterns['pattern_strength'] = min(100, patterns['pattern_score'] * 2)
        elif patterns['pattern_score'] < -15:
            patterns['trend'] = 'BEARISH'
            patterns['pattern_strength'] = min(100, abs(patterns['pattern_score']) * 2)
        else:
            patterns['trend'] = 'NEUTRAL'
            patterns['pattern_strength'] = 50
        
        return patterns


class TechnicalAnalyzer:
    """Advanced technical analysis with multiple indicators"""
    
    @staticmethod
    def calculate_indicators(df: pd.DataFrame) -> Dict[str, float]:
        """Calculate technical indicators"""
        indicators = {}
        
        if len(df) < 50:
            return indicators
        
        df = df.copy()
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        df['EMA_12'] = df['Close'].ewm(span=12, adjust=False).mean()
        df['EMA_26'] = df['Close'].ewm(span=26, adjust=False).mean()
        
        # RSI
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        # MACD
        df['MACD'] = df['EMA_12'] - df['EMA_26']
        df['Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
        df['MACD_Hist'] = df['MACD'] - df['Signal']
        
        # Bollinger Bands
        df['BB_Middle'] = df['Close'].rolling(window=20).mean()
        bb_std = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
        df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
        
        # Volume Analysis
        df['Volume_SMA'] = df['Volume'].rolling(window=20).mean()
        
        # ATR
        high_low = df['High'] - df['Low']
        high_close = abs(df['High'] - df['Close'].shift())
        low_close = abs(df['Low'] - df['Close'].shift())
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = ranges.max(axis=1)
        df['ATR'] = true_range.rolling(14).mean()
        
        latest = df.iloc[-1]
        indicators['rsi'] = latest['RSI']
        indicators['macd'] = latest['MACD']
        indicators['macd_signal'] = latest['Signal']
        indicators['price'] = latest['Close']
        indicators['sma_20'] = latest['SMA_20']
        indicators['sma_50'] = latest['SMA_50']
        indicators['bb_upper'] = latest['BB_Upper']
        indicators['bb_lower'] = latest['BB_Lower']
        indicators['volume_ratio'] = latest['Volume'] / latest['Volume_SMA'] if latest['Volume_SMA'] > 0 else 1
        indicators['atr'] = latest['ATR']
        
        return indicators
    
    @staticmethod
    def score_technical(indicators: Dict[str, float]) -> Tuple[float, List[str]]:
        """Score technical indicators (0-100)"""
        score = 0
        signals = []
        
        if not indicators:
            return 50, ["Technical data unavailable"]
        
        # RSI Analysis
        rsi = indicators.get('rsi', 50)
        if pd.notna(rsi):
            if rsi < 30:
                score += 30
                signals.append(f"RSI Oversold ({rsi:.1f}) - Strong Buy")
            elif rsi < 40:
                score += 20
                signals.append(f"RSI Low ({rsi:.1f}) - Buy Signal")
            elif rsi > 70:
                score -= 30
                signals.append(f"RSI Overbought ({rsi:.1f}) - Sell")
            elif rsi > 60:
                score -= 10
                signals.append(f"RSI High ({rsi:.1f}) - Caution")
            else:
                score += 10
                signals.append(f"RSI Neutral ({rsi:.1f})")
        
        # MACD Analysis
        macd = indicators.get('macd', 0)
        signal = indicators.get('macd_signal', 0)
        if pd.notna(macd) and pd.notna(signal):
            if macd > signal and macd > 0:
                score += 25
                signals.append("MACD Bullish Crossover")
            elif macd > signal:
                score += 15
                signals.append("MACD Positive Momentum")
            elif macd < signal and macd < 0:
                score -= 25
                signals.append("MACD Bearish Crossover")
        
        # Moving Average Analysis
        price = indicators.get('price', 0)
        sma_20 = indicators.get('sma_20', 0)
        sma_50 = indicators.get('sma_50', 0)
        
        if pd.notna(price) and pd.notna(sma_20) and pd.notna(sma_50):
            if price > sma_20 > sma_50:
                score += 25
                signals.append("Price Above Both MAs - Strong Uptrend")
            elif price > sma_20:
                score += 15
                signals.append("Price Above 20 SMA - Uptrend")
            elif price < sma_20 < sma_50:
                score -= 25
                signals.append("Price Below Both MAs - Downtrend")
        
        # Bollinger Bands
        bb_upper = indicators.get('bb_upper', 0)
        bb_lower = indicators.get('bb_lower', 0)
        if pd.notna(price) and pd.notna(bb_upper) and pd.notna(bb_lower):
            if price <= bb_lower:
                score += 20
                signals.append("Price at Lower BB - Oversold")
            elif price >= bb_upper:
                score -= 20
                signals.append("Price at Upper BB - Overbought")
        
        # Volume Analysis
        vol_ratio = indicators.get('volume_ratio', 1)
        if pd.notna(vol_ratio):
            if vol_ratio > 1.5:
                score += 10
                signals.append(f"High Volume ({vol_ratio:.1f}x avg)")
            elif vol_ratio > 1.2:
                score += 5
                signals.append("Above Average Volume")
        
        score = max(0, min(100, score + 50))
        return score, signals


# Import other analyzers from existing modules
from utils.fundamental_analysis import FundamentalAnalyzer as BaseFundamentalAnalyzer
from utils.sentiment_analysis import SentimentAnalyzer as BaseSentimentAnalyzer


class AdvancedStockAnalyzer:
    """Main analyzer combining all analysis methods"""
    
    def __init__(self):
        self.candlestick_analyzer = CandlestickPatternAnalyzer()
        self.technical_analyzer = TechnicalAnalyzer()
        
        # Import insider analyzer
        try:
            from insider_analyzer import InsiderAnalyzer
            self.insider_analyzer = InsiderAnalyzer()
            self.insider_available = True
        except ImportError:
            self.insider_analyzer = None
            self.insider_available = False
            print("Warning: Insider analyzer not available")
    
    def calculate_expected_days(self, current_price: float, target_price: float, 
                               df: pd.DataFrame, indicators: Dict) -> tuple[int, str]:
        """Calculate expected days to reach target based on momentum and volatility"""
        
        # Calculate average daily return
        daily_returns = df['Close'].pct_change().dropna()
        avg_daily_return = daily_returns.mean()
        
        # Calculate volatility
        volatility = daily_returns.std()
        
        # Get momentum indicators
        rsi = indicators.get('rsi', 50)
        macd = indicators.get('macd', 0)
        
        # Calculate required return
        required_return = (target_price - current_price) / current_price
        
        # Base calculation: days = required_return / avg_daily_return
        if avg_daily_return > 0:
            base_days = int(required_return / avg_daily_return)
        else:
            base_days = 180  # Default to 6 months if no positive momentum
        
        # Adjust based on momentum
        if rsi > 70 or macd < 0:  # Overbought or negative momentum
            base_days = int(base_days * 1.5)  # Takes longer
        elif rsi < 30 and macd > 0:  # Oversold with positive momentum
            base_days = int(base_days * 0.7)  # Faster
        
        # Adjust based on volatility
        if volatility > 0.03:  # High volatility
            base_days = int(base_days * 0.8)  # Faster moves
        elif volatility < 0.01:  # Low volatility
            base_days = int(base_days * 1.3)  # Slower moves
        
        # Cap at reasonable ranges
        base_days = max(5, min(base_days, 720))  # Between 5 days and 2 years
        
        # Categorize
        if base_days <= 15:
            category = "Under 15 days"
        elif base_days <= 30:
            category = "15-30 days"
        elif base_days <= 60:
            category = "30-60 days"
        elif base_days <= 90:
            category = "60-90 days"
        elif base_days <= 180:
            category = "90-180 days"
        elif base_days <= 360:
            category = "180-360 days"
        else:
            category = "360+ days"
        
        return base_days, category
    
    def generate_detailed_analysis(self, analysis: Dict, df: pd.DataFrame, 
                                  indicators: Dict) -> Dict:
        """Generate detailed analysis with reasons for recommendation"""
        
        reasons = []
        strengths = []
        weaknesses = []
        
        # Technical Analysis Reasons
        rsi = indicators.get('rsi', 50)
        macd = indicators.get('macd', 0)
        macd_signal = indicators.get('macd_signal', 0)
        sma_20 = indicators.get('sma_20', 0)
        sma_50 = indicators.get('sma_50', 0)
        bb_upper = indicators.get('bb_upper', 0)
        bb_lower = indicators.get('bb_lower', 0)
        current_price = analysis['price']
        
        # RSI Analysis
        if rsi < 30:
            strengths.append(f"RSI at {rsi:.1f} indicates oversold condition - strong buy signal")
            reasons.append("Oversold RSI suggests potential reversal")
        elif rsi > 70:
            weaknesses.append(f"RSI at {rsi:.1f} indicates overbought condition - caution advised")
            reasons.append("Overbought RSI suggests potential pullback")
        else:
            reasons.append(f"RSI at {rsi:.1f} is in neutral zone")
        
        # MACD Analysis
        if macd > macd_signal and macd > 0:
            strengths.append("MACD shows bullish crossover with positive momentum")
            reasons.append("Strong upward momentum confirmed by MACD")
        elif macd < macd_signal and macd < 0:
            weaknesses.append("MACD shows bearish crossover with negative momentum")
            reasons.append("Downward momentum confirmed by MACD")
        
        # Moving Average Analysis
        if pd.notna(sma_20) and pd.notna(sma_50):
            if current_price > sma_20 > sma_50:
                strengths.append("Price above both 20-day and 50-day moving averages - strong uptrend")
                reasons.append("Golden cross pattern - bullish trend")
            elif current_price < sma_20 < sma_50:
                weaknesses.append("Price below both moving averages - downtrend")
                reasons.append("Death cross pattern - bearish trend")
        
        # Bollinger Bands Analysis
        if pd.notna(bb_upper) and pd.notna(bb_lower):
            if current_price <= bb_lower:
                strengths.append("Price at lower Bollinger Band - potential bounce")
                reasons.append("Oversold on Bollinger Bands")
            elif current_price >= bb_upper:
                weaknesses.append("Price at upper Bollinger Band - potential resistance")
                reasons.append("Overbought on Bollinger Bands")
        
        # Candlestick Pattern Analysis
        patterns = analysis['candlestick_patterns']
        if patterns['bullish_patterns']:
            strengths.append(f"Bullish patterns detected: {', '.join(patterns['bullish_patterns'][:3])}")
            reasons.append("Bullish candlestick formations support upward move")
        if patterns['bearish_patterns']:
            weaknesses.append(f"Bearish patterns detected: {', '.join(patterns['bearish_patterns'][:3])}")
            reasons.append("Bearish candlestick formations suggest caution")
        
        # Volume Analysis
        recent_volume = df['Volume'].tail(5).mean()
        avg_volume = df['Volume'].mean()
        if recent_volume > avg_volume * 1.5:
            strengths.append("High volume confirms strong interest")
            reasons.append("Above-average volume supports the move")
        elif recent_volume < avg_volume * 0.5:
            weaknesses.append("Low volume indicates weak participation")
            reasons.append("Below-average volume - lack of conviction")
        
        # Risk Assessment
        risk_score = analysis['risk_score']
        if risk_score < 40:
            strengths.append(f"Low risk score ({risk_score:.1f}) - stable stock")
        elif risk_score > 60:
            weaknesses.append(f"High risk score ({risk_score:.1f}) - volatile stock")
            reasons.append("High volatility requires tight stop loss")
        
        # Score-based recommendation
        total_score = analysis['total_score']
        if total_score >= 80:
            reasons.append(f"Exceptional score of {total_score:.1f}/100 - strong buy opportunity")
        elif total_score >= 70:
            reasons.append(f"Good score of {total_score:.1f}/100 - buy recommended")
        elif total_score >= 50:
            reasons.append(f"Moderate score of {total_score:.1f}/100 - hold position")
        else:
            reasons.append(f"Weak score of {total_score:.1f}/100 - consider selling")
        
        return {
            'reasons': reasons,
            'strengths': strengths,
            'weaknesses': weaknesses,
            'summary': self._generate_summary(analysis, strengths, weaknesses)
        }
    
    def _generate_summary(self, analysis: Dict, strengths: List[str], 
                         weaknesses: List[str]) -> str:
        """Generate executive summary"""
        recommendation = analysis['recommendation']
        symbol = analysis['symbol']
        score = analysis['total_score']
        
        if recommendation == 'BUY':
            summary = f"{symbol} shows strong buy signals with a score of {score:.1f}/100. "
            summary += f"The stock has {len(strengths)} positive factors supporting upward movement. "
            if weaknesses:
                summary += f"However, be aware of {len(weaknesses)} risk factors. "
            summary += "Consider entry with appropriate stop loss."
        elif recommendation == 'HOLD':
            summary = f"{symbol} is in a neutral zone with a score of {score:.1f}/100. "
            summary += "Mixed signals suggest holding current positions and waiting for clearer direction."
        else:
            summary = f"{symbol} shows weak signals with a score of {score:.1f}/100. "
            summary += f"The stock has {len(weaknesses)} negative factors. "
            summary += "Consider reducing exposure or exiting position."
        
        return summary
    
    def calculate_targets(self, current_price: float, atr: float, trend: str, df: pd.DataFrame = None, indicators: Dict = None) -> Dict[str, float]:
        """Calculate price targets and stop loss based on technical analysis"""
        
        # Calculate dynamic max return based on technical strength and volatility
        max_return_multiplier = 1.10  # Default 10%
        
        if df is not None and indicators is not None:
            # Calculate recent high/low for resistance/support
            recent_high = df['High'].tail(60).max()
            recent_low = df['Low'].tail(60).min()
            
            # Calculate potential based on recent range
            price_range_percent = ((recent_high - current_price) / current_price) * 100
            
            # Get momentum indicators
            rsi = indicators.get('rsi', 50)
            macd = indicators.get('macd', 0)
            
            # Calculate dynamic max return based on multiple factors
            if trend in ['BULLISH', 'BUY']:
                # Base multiplier on distance to recent high
                if price_range_percent > 0:
                    max_return_multiplier = 1 + min(price_range_percent / 100, 1.0)  # Cap at 100%
                else:
                    # If at recent high, use momentum to estimate further upside
                    if rsi < 70 and macd > 0:
                        max_return_multiplier = 1.15  # 15% if strong momentum
                    else:
                        max_return_multiplier = 1.08  # 8% if at resistance
                
                # Adjust based on RSI (oversold = more upside potential)
                if rsi < 30:
                    max_return_multiplier *= 1.2  # 20% bonus for oversold
                elif rsi < 40:
                    max_return_multiplier *= 1.1  # 10% bonus
                
                # Adjust based on volatility (higher volatility = higher potential)
                volatility = df['Close'].pct_change().std()
                if volatility > 0.03:  # High volatility
                    max_return_multiplier *= 1.15
                elif volatility > 0.02:
                    max_return_multiplier *= 1.08
        
        if trend in ['BULLISH', 'BUY']:
            target_1 = current_price * 1.02  # 2%
            target_2 = current_price * 1.05  # 5%
            # Ensure T3 is always greater than T2 (minimum 8%)
            target_3 = current_price * max(max_return_multiplier, 1.08)
            stop_loss = current_price * 0.97  # 3% stop loss
        elif trend in ['BEARISH', 'SELL']:
            target_1 = current_price * 0.98  # -2%
            target_2 = current_price * 0.95  # -5%
            # Ensure T3 is always less than T2 for bearish
            target_3 = current_price * min(max_return_multiplier, 0.92)  # At least -8%
            stop_loss = current_price * 1.03
        else:  # HOLD
            target_1 = current_price * 1.02
            target_2 = current_price * 1.05
            target_3 = current_price * max(max_return_multiplier, 1.08)
            stop_loss = current_price * 0.98
        
        # Calculate return percentages
        return_min = ((target_1 - current_price) / current_price) * 100
        return_max = ((target_3 - current_price) / current_price) * 100
        
        # Ensure max > min for bullish, max < min for bearish
        if trend in ['BULLISH', 'BUY', 'HOLD'] and return_max <= return_min:
            return_max = return_min + 6  # At least 6% more than min
            target_3 = current_price * (1 + return_max / 100)
        
        return {
            'target_1': target_1,
            'target_2': target_2,
            'target_3': target_3,
            'stop_loss': stop_loss,
            'max_return_percent': return_max
        }
    
    def analyze_stock(self, ticker: str, period: str = '3mo') -> Optional[Dict[str, any]]:
        """Comprehensive analysis of a single stock"""
        try:
            print(f"  Analyzing {ticker}...")
            stock = yf.Ticker(ticker)
            df = stock.history(period=period)
            
            if df.empty or len(df) < 20:
                return None
            
            info = stock.info
            company_name = info.get('longName', ticker)
            
            # Candlestick patterns
            pattern_analysis = self.candlestick_analyzer.identify_patterns(df)
            
            # Technical indicators
            indicators = self.technical_analyzer.calculate_indicators(df)
            technical_score, technical_signals = self.technical_analyzer.score_technical(indicators)
            
            # Insider analysis
            insider_score = 50  # Default neutral
            insider_analysis = None
            if self.insider_available:
                try:
                    insider_analysis = self.insider_analyzer.analyze_insider_activity(
                        ticker, 
                        df['Close'].iloc[-1],
                        months=12
                    )
                    insider_score = insider_analysis['insider_score']
                except Exception as e:
                    print(f"    Warning: Could not fetch insider data - {str(e)}")
                    insider_score = 50
            
            # Calculate scores (now including insider)
            pattern_score = max(0, min(100, pattern_analysis['pattern_score'] + 50))
            
            # Weighted total score: Technical 50%, Pattern 30%, Insider 20%
            total_score = (technical_score * 0.5 + 
                          pattern_score * 0.3 + 
                          insider_score * 0.2)
            
            # Risk and recommendation
            volatility = df['Close'].pct_change().std() * 100
            risk_score = min(100, volatility * 20)
            
            if total_score >= 70:
                recommendation = 'BUY'
            elif total_score >= 50:
                recommendation = 'HOLD'
            else:
                recommendation = 'SELL'
            
            # Targets with dynamic max return calculation
            current_price = df['Close'].iloc[-1]
            atr = indicators.get('atr', current_price * 0.02)
            targets = self.calculate_targets(current_price, atr, recommendation, df, indicators)
            
            expected_return_min = ((targets['target_1'] - current_price) / current_price) * 100
            expected_return_max = ((targets['target_3'] - current_price) / current_price) * 100
            
            # Calculate expected days for each target
            days_t1, category_t1 = self.calculate_expected_days(current_price, targets['target_1'], df, indicators)
            days_t2, category_t2 = self.calculate_expected_days(current_price, targets['target_2'], df, indicators)
            days_t3, category_t3 = self.calculate_expected_days(current_price, targets['target_3'], df, indicators)
            
            all_signals = technical_signals + [f"Candlestick: {pattern_analysis['trend']}"]
            if pattern_analysis['bullish_patterns']:
                all_signals.append(f"Bullish: {', '.join(pattern_analysis['bullish_patterns'][:2])}")
            if pattern_analysis['bearish_patterns']:
                all_signals.append(f"Bearish: {', '.join(pattern_analysis['bearish_patterns'][:2])}")
            
            analysis_result = {
                'symbol': ticker,
                'name': company_name,
                'price': current_price,
                'total_score': total_score,
                'technical_score': technical_score,
                'pattern_score': pattern_score,
                'insider_score': insider_score,
                'risk_score': risk_score,
                'recommendation': recommendation,
                'expected_return_min': expected_return_min,
                'expected_return_max': expected_return_max,
                **targets,
                'days_to_t1': days_t1,
                'days_to_t2': days_t2,
                'days_to_t3': days_t3,
                'timeline_t1': category_t1,
                'timeline_t2': category_t2,
                'timeline_t3': category_t3,
                'signals': all_signals,
                'candlestick_patterns': pattern_analysis,
                'indicators': indicators,
                'insider_analysis': insider_analysis,
                'df': df  # Store for detailed analysis
            }
            
            # Generate detailed analysis
            detailed = self.generate_detailed_analysis(analysis_result, df, indicators)
            analysis_result['detailed_analysis'] = detailed
            
            return analysis_result
        except Exception as e:
            print(f"  Error: {str(e)}")
            return None
    
    def analyze_market(self, tickers: List[str], limit: int = 10, min_return: float = 2.0,
                      time_horizon: str = 'all', max_days: int = None) -> pd.DataFrame:
        """
        Analyze stocks with minimum return filter and time horizon
        
        Args:
            tickers: List of stock tickers
            limit: Maximum number of results
            min_return: Minimum expected return percentage
            time_horizon: 'short' (0-30 days), 'medium' (30-90 days), 'long' (90+ days), or 'all'
            max_days: Maximum days to reach target (overrides time_horizon)
        """
        results = []
        
        print(f"\nAnalyzing {len(tickers)} stocks...")
        for i, ticker in enumerate(tickers):
            print(f"[{i+1}/{len(tickers)}] {ticker}")
            analysis = self.analyze_stock(ticker, period='3mo')
            
            if analysis and analysis['expected_return_min'] >= min_return:
                # Apply time horizon filter
                if time_horizon != 'all' or max_days is not None:
                    # Check which target to use based on min_return
                    if min_return <= 2:
                        days_to_target = analysis.get('days_to_t1', 999)
                    elif min_return <= 5:
                        days_to_target = analysis.get('days_to_t2', 999)
                    else:
                        days_to_target = analysis.get('days_to_t3', 999)
                    
                    # Filter by max_days if specified
                    if max_days is not None:
                        if days_to_target > max_days:
                            continue
                    # Filter by time_horizon
                    elif time_horizon == 'short' and days_to_target > 30:
                        continue
                    elif time_horizon == 'medium' and (days_to_target <= 30 or days_to_target > 90):
                        continue
                    elif time_horizon == 'long' and days_to_target <= 90:
                        continue
                
                results.append(analysis)
        
        if results:
            df = pd.DataFrame(results)
            df = df.sort_values('total_score', ascending=False).head(limit)
            return df
        
        return pd.DataFrame()


if __name__ == "__main__":
    analyzer = AdvancedStockAnalyzer()
    
    # Test with a single stock
    result = analyzer.analyze_stock('RELIANCE.NS', period='3mo')
    
    if result:
        print(f"\n{'='*60}")
        print(f"Analysis for {result['name']}")
        print(f"{'='*60}")
        print(f"Price: ₹{result['price']:.2f}")
        print(f"Total Score: {result['total_score']:.1f}/100")
        print(f"Recommendation: {result['recommendation']}")
        print(f"Expected Return: {result['expected_return_min']:.1f}% to {result['expected_return_max']:.1f}%")
        print(f"\nTargets:")
        print(f"  T1: ₹{result['target_1']:.2f} (+{((result['target_1']/result['price']-1)*100):.1f}%)")
        print(f"  T2: ₹{result['target_2']:.2f} (+{((result['target_2']/result['price']-1)*100):.1f}%)")
        print(f"  T3: ₹{result['target_3']:.2f} (+{((result['target_3']/result['price']-1)*100):.1f}%)")
        print(f"Stop Loss: ₹{result['stop_loss']:.2f} ({((result['stop_loss']/result['price']-1)*100):.1f}%)")
        print(f"\nKey Signals:")
        for signal in result['signals'][:5]:
            if signal:
                print(f"  • {signal}")
