"""
Stock data fetching and processing module
"""
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import config


class StockDataFetcher:
    def __init__(self):
        self.nse_suffix = config.NSE_SUFFIX
        self.bse_suffix = config.BSE_SUFFIX
    
    def get_nifty_500_stocks(self):
        """
        Get list of NIFTY 500 stocks (reputable Indian stocks)
        Returns list of stock symbols
        """
        # Common NIFTY 500 stocks - in production, this should be fetched from NSE website
        # For now, using a curated list of popular stocks under 500 INR
        stocks = [
            'TATASTEEL', 'SAIL', 'NMDC', 'COALINDIA', 'ONGC', 'BPCL', 'IOC',
            'HINDALCO', 'VEDL', 'JINDALSTEL', 'JSWSTEEL', 'NATIONALUM',
            'BANKBARODA', 'PNB', 'CANBK', 'UNIONBANK', 'IDFCFIRSTB',
            'IDEA', 'ZEEL', 'YESBANK', 'SUZLON', 'RPOWER',
            'ASHOKLEY', 'TATAPOWER', 'ADANIPOWER', 'NTPC', 'POWERGRID',
            'RECLTD', 'PFC', 'IRFC', 'IRCTC', 'CONCOR',
            'BHEL', 'BEL', 'HAL', 'BEML', 'NBCC',
            'DIXON', 'AMBER', 'POLYCAB', 'HAVELLS', 'CROMPTON',
            'VOLTAS', 'BLUESTARCO', 'SYMPHONY', 'ORIENTELEC',
            'MANAPPURAM', 'MUTHOOTFIN', 'CHOLAFIN', 'LICHSGFIN',
            'SBIN', 'FEDERALBNK', 'BANDHANBNK', 'RBLBANK',
            'INDHOTEL', 'LEMONTREE', 'CHALET', 'EIH',
            'GMRINFRA', 'ADANIPORTS', 'ADANIENT', 'ADANIGREEN',
            'TATACOMM', 'MTNL', 'ROUTE', 'NETWORK18',
            'SUNPHARMA', 'DRREDDY', 'CIPLA', 'AUROPHARMA', 'LUPIN',
            'DIVISLAB', 'BIOCON', 'TORNTPHARM', 'ALKEM', 'LALPATHLAB',
            'ITC', 'GODREJCP', 'DABUR', 'MARICO', 'EMAMILTD',
            'JUBLFOOD', 'WESTLIFE', 'SAPPHIRE', 'RELAXO',
            'INDIACEM', 'RAMCOCEM', 'JKCEMENT', 'HEIDELBERG',
            'CUMMINSIND', 'THERMAX', 'SIEMENS', 'ABB', 'SCHNEIDER',
            'ASTRAL', 'SUPREMEIND', 'NILKAMAL', 'RELAXO',
            'TRENT', 'SHOPERSTOP', 'VMART', 'ADITYA',
            'GRAPHITE', 'EIDPARRY', 'DALBHARAT', 'JKLAKSHMI'
        ]
        
        return [f"{stock}{self.nse_suffix}" for stock in stocks]
    
    def filter_stocks_by_price(self, max_price=500):
        """
        Filter stocks that are under the specified price
        """
        all_stocks = self.get_nifty_500_stocks()
        filtered_stocks = []
        
        for symbol in all_stocks:
            try:
                stock = yf.Ticker(symbol)
                info = stock.info
                current_price = info.get('currentPrice') or info.get('regularMarketPrice', 0)
                
                if current_price > 0 and current_price <= max_price:
                    filtered_stocks.append({
                        'symbol': symbol,
                        'name': info.get('longName', symbol.replace(self.nse_suffix, '')),
                        'price': current_price,
                        'sector': info.get('sector', 'Unknown'),
                        'industry': info.get('industry', 'Unknown')
                    })
            except Exception as e:
                print(f"Error fetching {symbol}: {str(e)}")
                continue
        
        return pd.DataFrame(filtered_stocks)
    
    def get_intraday_data(self, symbol, interval='15m', period='5d'):
        """
        Get intraday data for technical analysis
        interval: 15m, 1h, etc.
        period: 1d, 5d, 1mo, etc.
        """
        try:
            stock = yf.Ticker(symbol)
            data = stock.history(period=period, interval=interval)
            return data
        except Exception as e:
            print(f"Error fetching intraday data for {symbol}: {str(e)}")
            return pd.DataFrame()
    
    def get_daily_data(self, symbol, period='1y'):
        """
        Get daily historical data
        """
        try:
            stock = yf.Ticker(symbol)
            data = stock.history(period=period)
            return data
        except Exception as e:
            print(f"Error fetching daily data for {symbol}: {str(e)}")
            return pd.DataFrame()
    
    def get_fundamental_data(self, symbol):
        """
        Get fundamental data for a stock
        """
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            fundamentals = {
                'market_cap': info.get('marketCap', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'pb_ratio': info.get('priceToBook', 0),
                'debt_to_equity': info.get('debtToEquity', 0),
                'roe': info.get('returnOnEquity', 0),
                'profit_margin': info.get('profitMargins', 0),
                'revenue_growth': info.get('revenueGrowth', 0),
                'earnings_growth': info.get('earningsGrowth', 0),
                'dividend_yield': info.get('dividendYield', 0),
                'beta': info.get('beta', 1),
                'fifty_two_week_high': info.get('fiftyTwoWeekHigh', 0),
                'fifty_two_week_low': info.get('fiftyTwoWeekLow', 0),
                'avg_volume': info.get('averageVolume', 0),
                'sector': info.get('sector', 'Unknown'),
                'industry': info.get('industry', 'Unknown')
            }
            
            return fundamentals
        except Exception as e:
            print(f"Error fetching fundamentals for {symbol}: {str(e)}")
            return {}
    
    def get_stock_info(self, symbol):
        """
        Get comprehensive stock information
        """
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            return {
                'symbol': symbol,
                'name': info.get('longName', symbol),
                'current_price': info.get('currentPrice') or info.get('regularMarketPrice', 0),
                'previous_close': info.get('previousClose', 0),
                'open': info.get('open', 0),
                'day_high': info.get('dayHigh', 0),
                'day_low': info.get('dayLow', 0),
                'volume': info.get('volume', 0),
                'market_cap': info.get('marketCap', 0),
                'sector': info.get('sector', 'Unknown'),
                'industry': info.get('industry', 'Unknown')
            }
        except Exception as e:
            print(f"Error fetching stock info for {symbol}: {str(e)}")
            return None
