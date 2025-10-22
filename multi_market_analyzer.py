"""
Multi-Market Stock Analyzer
Supports India, US, Hong Kong, and China markets
"""
import pandas as pd
import yfinance as yf
from datetime import datetime
import market_config
from utils.stock_data import StockDataFetcher
from utils.technical_analysis import TechnicalAnalyzer
from utils.us_market_analyzer import USMarketAnalyzer
from utils.asian_market_analyzer import HongKongMarketAnalyzer, ChinaMarketAnalyzer
from stock_analyzer import StockAnalyzer


class MultiMarketAnalyzer:
    def __init__(self):
        self.india_analyzer = StockAnalyzer()
        self.us_analyzer = USMarketAnalyzer()
        self.hk_analyzer = HongKongMarketAnalyzer()
        self.china_analyzer = ChinaMarketAnalyzer()
        self.technical_analyzer = TechnicalAnalyzer()
    
    def get_stocks_for_market(self, market):
        """Get list of stocks to analyze for each market"""
        if market == 'US':
            return market_config.POPULAR_STOCKS['US']
        elif market == 'HONG_KONG':
            return [f"{code}.HK" for code in market_config.POPULAR_STOCKS['HONG_KONG']]
        elif market == 'CHINA':
            return [f"{code}.SS" for code in market_config.POPULAR_STOCKS['CHINA']]
        else:  # INDIA
            return self.india_analyzer.data_fetcher.get_nifty_500_stocks()
    
    def filter_by_price(self, symbols, market):
        """Filter stocks by price threshold"""
        max_price = market_config.MARKETS[market]['max_price']
        filtered = []
        
        for symbol in symbols:
            try:
                stock = yf.Ticker(symbol)
                info = stock.info
                price = info.get('currentPrice') or info.get('regularMarketPrice', 0)
                
                if 0 < price <= max_price:
                    filtered.append({
                        'symbol': symbol,
                        'price': price,
                        'name': info.get('longName', symbol)
                    })
            except Exception as e:
                print(f"Error fetching {symbol}: {e}")
                continue
        
        return filtered
    
    def analyze_us_stock(self, symbol, name):
        """Analyze US market stock"""
        print(f"Analyzing {symbol} - {name}...")
        
        try:
            # Get stock data
            stock = yf.Ticker(symbol)
            info = stock.info
            current_price = info.get('currentPrice') or info.get('regularMarketPrice', 0)
            
            if current_price <= 0:
                return None
            
            # Technical analysis
            data_daily = stock.history(period='1y')
            data_daily = self.technical_analyzer.calculate_indicators(data_daily)
            
            technical_score = 50
            if not data_daily.empty:
                trend = self.technical_analyzer.analyze_trend(data_daily)
                momentum = self.technical_analyzer.calculate_momentum(data_daily)
                technical_score = (trend['strength'] + momentum['momentum']) / 2
            
            # US-specific analysis
            us_analysis = self.us_analyzer.comprehensive_us_analysis(symbol)
            
            # Calculate total score
            total_score = (technical_score * 0.2) + (us_analysis['total_score'] * 0.8)
            
            # Risk assessment
            volatility = self.technical_analyzer.calculate_volatility(data_daily)
            risk_score = min(100, volatility.get('volatility', 30) * 2)
            
            # Targets and stop loss
            atr = volatility.get('atr', current_price * 0.02)
            targets = self.technical_analyzer.calculate_targets_and_stoploss(
                current_price, data_daily, atr
            )
            
            # Recommendation
            if total_score >= 70:
                recommendation = 'BUY'
            elif total_score >= 50:
                recommendation = 'HOLD'
            else:
                recommendation = 'SELL'
            
            return {
                'symbol': symbol,
                'name': name,
                'market': 'US',
                'price': current_price,
                'total_score': round(total_score, 2),
                'technical_score': round(technical_score, 2),
                'us_specific_score': us_analysis['total_score'],
                'risk_score': round(risk_score, 2),
                'recommendation': recommendation,
                'target_1': targets['target_1'],
                'target_2': targets['target_2'],
                'target_3': targets['target_3'],
                'stop_loss': targets['stop_loss'],
                'signals': us_analysis['signals'],
                'details': us_analysis['details']
            }
        
        except Exception as e:
            print(f"Error analyzing {symbol}: {e}")
            return None
    
    def analyze_hk_stock(self, symbol, name):
        """Analyze Hong Kong market stock"""
        print(f"Analyzing {symbol} - {name}...")
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            current_price = info.get('currentPrice') or info.get('regularMarketPrice', 0)
            
            if current_price <= 0:
                return None
            
            # Technical analysis
            data_daily = stock.history(period='1y')
            data_daily = self.technical_analyzer.calculate_indicators(data_daily)
            
            technical_score = 50
            if not data_daily.empty:
                trend = self.technical_analyzer.analyze_trend(data_daily)
                momentum = self.technical_analyzer.calculate_momentum(data_daily)
                technical_score = (trend['strength'] + momentum['momentum']) / 2
            
            # HK-specific analysis
            hk_analysis = self.hk_analyzer.comprehensive_hk_analysis(symbol)
            
            # Calculate total score
            total_score = (technical_score * 0.25) + (hk_analysis['total_score'] * 0.75)
            
            # Risk and targets
            volatility = self.technical_analyzer.calculate_volatility(data_daily)
            risk_score = min(100, volatility.get('volatility', 30) * 2)
            atr = volatility.get('atr', current_price * 0.02)
            targets = self.technical_analyzer.calculate_targets_and_stoploss(
                current_price, data_daily, atr
            )
            
            recommendation = 'BUY' if total_score >= 70 else ('HOLD' if total_score >= 50 else 'SELL')
            
            return {
                'symbol': symbol,
                'name': name,
                'market': 'HONG_KONG',
                'price': current_price,
                'total_score': round(total_score, 2),
                'technical_score': round(technical_score, 2),
                'hk_specific_score': hk_analysis['total_score'],
                'risk_score': round(risk_score, 2),
                'recommendation': recommendation,
                'target_1': targets['target_1'],
                'target_2': targets['target_2'],
                'target_3': targets['target_3'],
                'stop_loss': targets['stop_loss'],
                'signals': hk_analysis['signals']
            }
        
        except Exception as e:
            print(f"Error analyzing {symbol}: {e}")
            return None
    
    def analyze_china_stock(self, symbol, name):
        """Analyze China market stock"""
        print(f"Analyzing {symbol} - {name}...")
        
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            current_price = info.get('currentPrice') or info.get('regularMarketPrice', 0)
            
            if current_price <= 0:
                return None
            
            # Technical analysis
            data_daily = stock.history(period='1y')
            data_daily = self.technical_analyzer.calculate_indicators(data_daily)
            
            technical_score = 50
            if not data_daily.empty:
                trend = self.technical_analyzer.analyze_trend(data_daily)
                momentum = self.technical_analyzer.calculate_momentum(data_daily)
                technical_score = (trend['strength'] + momentum['momentum']) / 2
            
            # China-specific analysis
            china_analysis = self.china_analyzer.comprehensive_china_analysis(symbol)
            
            # Calculate total score
            total_score = (technical_score * 0.2) + (china_analysis['total_score'] * 0.8)
            
            # Risk and targets
            volatility = self.technical_analyzer.calculate_volatility(data_daily)
            risk_score = min(100, volatility.get('volatility', 30) * 2)
            atr = volatility.get('atr', current_price * 0.02)
            targets = self.technical_analyzer.calculate_targets_and_stoploss(
                current_price, data_daily, atr
            )
            
            recommendation = 'BUY' if total_score >= 70 else ('HOLD' if total_score >= 50 else 'SELL')
            
            return {
                'symbol': symbol,
                'name': name,
                'market': 'CHINA',
                'price': current_price,
                'total_score': round(total_score, 2),
                'technical_score': round(technical_score, 2),
                'china_specific_score': china_analysis['total_score'],
                'risk_score': round(risk_score, 2),
                'recommendation': recommendation,
                'target_1': targets['target_1'],
                'target_2': targets['target_2'],
                'target_3': targets['target_3'],
                'stop_loss': targets['stop_loss'],
                'signals': china_analysis['signals']
            }
        
        except Exception as e:
            print(f"Error analyzing {symbol}: {e}")
            return None
    
    def analyze_market(self, market='INDIA', limit=10):
        """Analyze stocks for a specific market"""
        print(f"\n{'='*60}")
        print(f"{market_config.MARKETS[market]['name']} Analysis")
        print(f"{'='*60}\n")
        
        if market == 'INDIA':
            # Use existing Indian analyzer
            return self.india_analyzer.scan_and_analyze_all_stocks()
        
        # Get stocks for market
        symbols = self.get_stocks_for_market(market)
        filtered_stocks = self.filter_by_price(symbols[:50], market)  # Limit to 50 for speed
        
        print(f"Found {len(filtered_stocks)} stocks under {market_config.MARKETS[market]['currency']}{market_config.MARKETS[market]['max_price']}")
        
        # Analyze each stock
        results = []
        for stock_info in filtered_stocks[:30]:  # Analyze top 30
            if market == 'US':
                result = self.analyze_us_stock(stock_info['symbol'], stock_info['name'])
            elif market == 'HONG_KONG':
                result = self.analyze_hk_stock(stock_info['symbol'], stock_info['name'])
            elif market == 'CHINA':
                result = self.analyze_china_stock(stock_info['symbol'], stock_info['name'])
            
            if result:
                results.append(result)
        
        # Sort and return top recommendations
        if results:
            df = pd.DataFrame(results)
            df = df.sort_values('total_score', ascending=False)
            return df.head(limit)
        
        return pd.DataFrame()
