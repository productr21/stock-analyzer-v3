"""
Technical Analysis Module
Multi-timeframe analysis with various indicators
"""
import pandas as pd
import numpy as np
from ta.trend import MACD, EMAIndicator, SMAIndicator
from ta.momentum import RSIIndicator, StochasticOscillator
from ta.volatility import BollingerBands, AverageTrueRange
from ta.volume import OnBalanceVolumeIndicator, VolumeWeightedAveragePrice
import config


class TechnicalAnalyzer:
    def __init__(self):
        self.rsi_period = config.RSI_PERIOD
        self.macd_fast = config.MACD_FAST
        self.macd_slow = config.MACD_SLOW
        self.macd_signal = config.MACD_SIGNAL
    
    def calculate_indicators(self, df):
        """
        Calculate all technical indicators for a given dataframe
        """
        if df.empty or len(df) < 50:
            return df
        
        # RSI
        rsi = RSIIndicator(close=df['Close'], window=self.rsi_period)
        df['RSI'] = rsi.rsi()
        
        # MACD
        macd = MACD(close=df['Close'], 
                    window_fast=self.macd_fast,
                    window_slow=self.macd_slow,
                    window_sign=self.macd_signal)
        df['MACD'] = macd.macd()
        df['MACD_Signal'] = macd.macd_signal()
        df['MACD_Diff'] = macd.macd_diff()
        
        # Bollinger Bands
        bb = BollingerBands(close=df['Close'], window=config.BB_PERIOD, window_dev=config.BB_STD)
        df['BB_High'] = bb.bollinger_hband()
        df['BB_Mid'] = bb.bollinger_mavg()
        df['BB_Low'] = bb.bollinger_lband()
        df['BB_Width'] = bb.bollinger_wband()
        
        # Moving Averages
        df['EMA_9'] = EMAIndicator(close=df['Close'], window=9).ema_indicator()
        df['EMA_21'] = EMAIndicator(close=df['Close'], window=21).ema_indicator()
        df['SMA_50'] = SMAIndicator(close=df['Close'], window=50).sma_indicator()
        df['SMA_200'] = SMAIndicator(close=df['Close'], window=200).sma_indicator()
        
        # Stochastic
        stoch = StochasticOscillator(high=df['High'], low=df['Low'], close=df['Close'])
        df['Stoch_K'] = stoch.stoch()
        df['Stoch_D'] = stoch.stoch_signal()
        
        # ATR (Average True Range)
        atr = AverageTrueRange(high=df['High'], low=df['Low'], close=df['Close'])
        df['ATR'] = atr.average_true_range()
        
        # OBV (On Balance Volume)
        obv = OnBalanceVolumeIndicator(close=df['Close'], volume=df['Volume'])
        df['OBV'] = obv.on_balance_volume()
        
        # Volume analysis
        df['Volume_SMA'] = df['Volume'].rolling(window=20).mean()
        df['Volume_Ratio'] = df['Volume'] / df['Volume_SMA']
        
        return df
    
    def analyze_trend(self, df):
        """
        Analyze trend strength and direction
        """
        if df.empty or len(df) < 10:
            return {'trend': 'UNKNOWN', 'strength': 0}
        
        latest = df.iloc[-1]
        prev = df.iloc[-2]
        
        # Trend based on moving averages
        trend_score = 0
        
        # EMA crossovers
        if latest['EMA_9'] > latest['EMA_21']:
            trend_score += 1
        else:
            trend_score -= 1
        
        # Price vs SMA
        if latest['Close'] > latest['SMA_50']:
            trend_score += 1
        else:
            trend_score -= 1
        
        # MACD
        if latest['MACD'] > latest['MACD_Signal']:
            trend_score += 1
        else:
            trend_score -= 1
        
        # Determine trend
        if trend_score >= 2:
            trend = 'BULLISH'
            strength = min(100, (trend_score / 3) * 100)
        elif trend_score <= -2:
            trend = 'BEARISH'
            strength = min(100, abs(trend_score / 3) * 100)
        else:
            trend = 'NEUTRAL'
            strength = 50
        
        return {
            'trend': trend,
            'strength': strength,
            'score': trend_score
        }
    
    def calculate_momentum(self, df):
        """
        Calculate momentum indicators
        """
        if df.empty or len(df) < 10:
            return {'momentum': 0, 'signals': []}
        
        latest = df.iloc[-1]
        signals = []
        momentum_score = 0
        
        # RSI Analysis
        rsi = latest['RSI']
        if rsi < 30:
            signals.append('RSI Oversold - Potential Buy')
            momentum_score += 20
        elif rsi > 70:
            signals.append('RSI Overbought - Potential Sell')
            momentum_score -= 20
        elif 40 <= rsi <= 60:
            signals.append('RSI Neutral')
        
        # Stochastic
        if latest['Stoch_K'] < 20:
            signals.append('Stochastic Oversold')
            momentum_score += 15
        elif latest['Stoch_K'] > 80:
            signals.append('Stochastic Overbought')
            momentum_score -= 15
        
        # MACD Crossover
        prev = df.iloc[-2]
        if latest['MACD'] > latest['MACD_Signal'] and prev['MACD'] <= prev['MACD_Signal']:
            signals.append('MACD Bullish Crossover')
            momentum_score += 25
        elif latest['MACD'] < latest['MACD_Signal'] and prev['MACD'] >= prev['MACD_Signal']:
            signals.append('MACD Bearish Crossover')
            momentum_score -= 25
        
        # Normalize to 0-100
        momentum_score = max(0, min(100, 50 + momentum_score))
        
        return {
            'momentum': momentum_score,
            'signals': signals,
            'rsi': rsi
        }
    
    def calculate_volatility(self, df):
        """
        Calculate volatility metrics
        """
        if df.empty or len(df) < 10:
            return {'volatility': 0, 'atr': 0}
        
        latest = df.iloc[-1]
        
        # Bollinger Band Width
        bb_width = latest['BB_Width']
        
        # ATR as percentage of price
        atr_pct = (latest['ATR'] / latest['Close']) * 100
        
        # Historical volatility (standard deviation of returns)
        returns = df['Close'].pct_change().dropna()
        hist_vol = returns.std() * np.sqrt(252) * 100  # Annualized
        
        return {
            'volatility': hist_vol,
            'atr': latest['ATR'],
            'atr_pct': atr_pct,
            'bb_width': bb_width
        }
    
    def calculate_support_resistance(self, df, num_levels=3):
        """
        Calculate support and resistance levels
        """
        if df.empty or len(df) < 20:
            return {'support': [], 'resistance': []}
        
        # Use recent highs and lows
        recent_data = df.tail(50)
        
        # Find local maxima and minima
        highs = recent_data['High'].nlargest(num_levels).values
        lows = recent_data['Low'].nsmallest(num_levels).values
        
        return {
            'resistance': sorted(highs, reverse=True),
            'support': sorted(lows)
        }
    
    def multi_timeframe_analysis(self, data_15m, data_1h, data_daily):
        """
        Combine analysis from multiple timeframes
        """
        results = {
            '15min': {},
            '1hour': {},
            'daily': {}
        }
        
        # Analyze each timeframe
        for timeframe, df in [('15min', data_15m), ('1hour', data_1h), ('daily', data_daily)]:
            if df.empty:
                continue
            
            df = self.calculate_indicators(df)
            
            results[timeframe] = {
                'trend': self.analyze_trend(df),
                'momentum': self.calculate_momentum(df),
                'volatility': self.calculate_volatility(df),
                'support_resistance': self.calculate_support_resistance(df)
            }
        
        return results
    
    def calculate_technical_score(self, multi_tf_analysis):
        """
        Calculate overall technical score from multi-timeframe analysis
        """
        scores = []
        
        for timeframe, analysis in multi_tf_analysis.items():
            if not analysis:
                continue
            
            # Weight different timeframes
            weight = {'15min': 0.2, '1hour': 0.3, 'daily': 0.5}.get(timeframe, 0.33)
            
            trend_score = analysis['trend']['strength'] if analysis['trend']['trend'] == 'BULLISH' else (100 - analysis['trend']['strength'])
            momentum_score = analysis['momentum']['momentum']
            
            timeframe_score = (trend_score * 0.6 + momentum_score * 0.4) * weight
            scores.append(timeframe_score)
        
        return sum(scores) if scores else 50
    
    def calculate_expected_return(self, df, days=7):
        """
        Calculate expected return based on historical patterns
        """
        if df.empty or len(df) < days:
            return 0
        
        # Calculate average return over the period
        returns = df['Close'].pct_change(days).dropna()
        
        if len(returns) == 0:
            return 0
        
        # Use median to avoid outliers
        expected_return = returns.median() * 100
        
        return expected_return
    
    def calculate_targets_and_stoploss(self, current_price, df, atr):
        """
        Calculate target prices and stop loss
        """
        # Support and resistance levels
        sr = self.calculate_support_resistance(df)
        
        # ATR-based targets
        target_1 = current_price + (atr * 1.5)
        target_2 = current_price + (atr * 2.5)
        target_3 = current_price + (atr * 3.5)
        
        # Stop loss (1.5 ATR below current price)
        stop_loss = current_price - (atr * 1.5)
        
        # Adjust based on support/resistance if available
        if sr['resistance']:
            target_1 = min(target_1, sr['resistance'][0])
            if len(sr['resistance']) > 1:
                target_2 = min(target_2, sr['resistance'][1])
        
        if sr['support']:
            stop_loss = max(stop_loss, sr['support'][0])
        
        return {
            'target_1': round(target_1, 2),
            'target_2': round(target_2, 2),
            'target_3': round(target_3, 2),
            'stop_loss': round(stop_loss, 2),
            'risk_reward_ratio': round((target_1 - current_price) / (current_price - stop_loss), 2)
        }
