"""
Market-specific configuration for different stock markets
"""

# Market definitions
MARKETS = {
    'INDIA': {
        'name': 'Indian Market',
        'currency': '₹',
        'exchange_suffix': '.NS',  # NSE
        'alt_suffix': '.BO',  # BSE
        'max_price': 500,
        'min_return': 10,
        'trading_hours': '09:15-15:30 IST',
        'focus_areas': [
            'Technical Analysis',
            'Sentiment Analysis',
            'News Analysis',
            'Fundamental Ratios'
        ]
    },
    'US': {
        'name': 'US Market',
        'currency': '$',
        'exchange_suffix': '',  # No suffix for US stocks
        'max_price': 50,  # Under $50
        'min_return': 10,
        'trading_hours': '09:30-16:00 EST',
        'focus_areas': [
            'SEC Filings (10-K, 10-Q, 8-K)',
            'Insider Trading Activity',
            'Earnings Reports & Guidance',
            'Analyst Ratings & Price Targets',
            'Institutional Holdings',
            'M&A Activity',
            'FDA Approvals (Healthcare)',
            'Patent Filings'
        ]
    },
    'HONG_KONG': {
        'name': 'Hong Kong Market',
        'currency': 'HK$',
        'exchange_suffix': '.HK',
        'max_price': 50,  # Under HK$50
        'min_return': 10,
        'trading_hours': '09:30-16:00 HKT',
        'focus_areas': [
            'HKEX Regulatory Filings',
            'Mainland China Policy Impact',
            'Connect Scheme Flow',
            'Property Market Trends',
            'Banking Sector Health',
            'Cross-border M&A',
            'Regulatory Changes'
        ]
    },
    'CHINA': {
        'name': 'China Market',
        'currency': '¥',
        'exchange_suffix': '.SS',  # Shanghai
        'alt_suffix': '.SZ',  # Shenzhen
        'max_price': 50,  # Under ¥50
        'min_return': 10,
        'trading_hours': '09:30-15:00 CST',
        'focus_areas': [
            'Government Policy & Regulations',
            'CSRC Announcements',
            'State-owned Enterprise News',
            'Belt & Road Initiatives',
            'Technology Crackdowns',
            'Real Estate Sector',
            'Export/Import Data',
            'Party Congress Decisions'
        ]
    }
}

# US-specific data sources
US_DATA_SOURCES = {
    'sec_edgar': 'https://www.sec.gov/cgi-bin/browse-edgar',
    'insider_trading': 'http://openinsider.com',
    'earnings_calendar': 'https://finance.yahoo.com/calendar/earnings',
    'analyst_ratings': 'https://finviz.com',
    'institutional': 'https://whalewisdom.com'
}

# Hong Kong-specific data sources
HK_DATA_SOURCES = {
    'hkex': 'https://www.hkex.com.hk',
    'regulatory': 'https://www.sfc.hk',
    'connect_flow': 'https://www.hkex.com.hk/Market-Data/Statistics/Consolidated-Reports/HKEX-Fact-Book'
}

# China-specific data sources
CHINA_DATA_SOURCES = {
    'csrc': 'http://www.csrc.gov.cn',
    'sse': 'http://www.sse.com.cn',  # Shanghai Stock Exchange
    'szse': 'http://www.szse.cn',  # Shenzhen Stock Exchange
    'ndrc': 'https://en.ndrc.gov.cn'  # National Development and Reform Commission
}

# Scoring weights by market
MARKET_WEIGHTS = {
    'INDIA': {
        'technical_score': 30,
        'sentiment_score': 20,
        'news_score': 15,
        'fundamental_score': 20,
        'volume_score': 10,
        'momentum_score': 5
    },
    'US': {
        'technical_score': 20,
        'sec_filings_score': 25,
        'insider_trading_score': 15,
        'earnings_score': 15,
        'analyst_score': 10,
        'institutional_score': 10,
        'ma_score': 5
    },
    'HONG_KONG': {
        'technical_score': 25,
        'regulatory_score': 20,
        'mainland_policy_score': 20,
        'connect_flow_score': 15,
        'fundamental_score': 15,
        'sentiment_score': 5
    },
    'CHINA': {
        'technical_score': 20,
        'policy_score': 30,
        'regulatory_score': 20,
        'fundamental_score': 15,
        'sector_trend_score': 10,
        'sentiment_score': 5
    }
}

# Popular stock lists by market
POPULAR_STOCKS = {
    'US': [
        # Tech
        'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'NVDA', 'AMD', 'INTC',
        # Finance
        'BAC', 'JPM', 'WFC', 'C', 'GS',
        # Healthcare
        'JNJ', 'PFE', 'ABBV', 'MRK', 'UNH',
        # Consumer
        'WMT', 'HD', 'NKE', 'SBUX', 'MCD',
        # Energy
        'XOM', 'CVX', 'COP', 'SLB',
        # Penny/Small Cap (under $50)
        'F', 'SOFI', 'PLTR', 'NIO', 'LCID', 'RIVN', 'PLUG', 'SNAP'
    ],
    'HONG_KONG': [
        # Major stocks
        '0700', '9988', '0941', '1299', '2318', '0388', '1398', '3988',
        '0939', '1810', '0883', '2020', '1109', '0016', '0002', '0003'
    ],
    'CHINA': [
        # A-shares
        '600519', '600036', '601318', '600276', '600887', '601166',
        '600030', '601398', '601288', '600000', '601939', '601988'
    ]
}
