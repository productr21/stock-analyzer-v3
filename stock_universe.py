"""
Comprehensive Stock Universe for Analysis
Includes 150+ stocks: large-cap, mid-cap, and small-cap across sectors
"""

# India Nifty 50 - Large Cap
INDIA_NIFTY_50 = [
    'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'HINDUNILVR.NS',
    'ICICIBANK.NS', 'BHARTIARTL.NS', 'SBIN.NS', 'BAJFINANCE.NS', 'ITC.NS',
    'LT.NS', 'KOTAKBANK.NS', 'AXISBANK.NS', 'ASIANPAINT.NS', 'MARUTI.NS',
    'SUNPHARMA.NS', 'TITAN.NS', 'WIPRO.NS', 'HCLTECH.NS', 'ULTRACEMCO.NS',
    'NESTLEIND.NS', 'BAJAJFINSV.NS', 'POWERGRID.NS', 'NTPC.NS', 'ONGC.NS',
    'TATAMOTORS.NS', 'TATASTEEL.NS', 'ADANIPORTS.NS', 'COALINDIA.NS', 'M&M.NS',
    'TECHM.NS', 'HINDALCO.NS', 'JSWSTEEL.NS', 'INDUSINDBK.NS', 'DRREDDY.NS',
    'CIPLA.NS', 'DIVISLAB.NS', 'EICHERMOT.NS', 'HEROMOTOCO.NS', 'GRASIM.NS',
    'BRITANNIA.NS', 'APOLLOHOSP.NS', 'BPCL.NS', 'SHREECEM.NS', 'TATACONSUM.NS',
    'UPL.NS', 'SBILIFE.NS', 'HDFCLIFE.NS', 'BAJAJ-AUTO.NS', 'ADANIENT.NS'
]

# India Midcap - 60 stocks
INDIA_MIDCAP = [
    # Banking & Finance
    'BANKBARODA.NS', 'FEDERALBNK.NS', 'IDFCFIRSTB.NS', 'PNB.NS', 'CANBK.NS',
    'UNIONBANK.NS', 'LICHSGFIN.NS', 'RECLTD.NS', 'IRFC.NS', 'PFC.NS',
    'CHOLAFIN.NS', 'MUTHOOTFIN.NS', 'MANAPPURAM.NS', 'RBLBANK.NS', 'BANDHANBNK.NS',
    
    # IT & Technology
    'PERSISTENT.NS', 'COFORGE.NS', 'MPHASIS.NS', 'LTTS.NS', 'LTIM.NS',
    
    # Metals & Mining
    'SAIL.NS', 'JINDALSTEL.NS', 'VEDL.NS', 'NMDC.NS', 'HINDZINC.NS',
    'NATIONALUM.NS', 'MOIL.NS',
    
    # Power & Energy
    'TATAPOWER.NS', 'ADANIPOWER.NS', 'TORNTPOWER.NS', 'NHPC.NS', 'SJVN.NS',
    
    # Auto & Components
    'ASHOKLEY.NS', 'ESCORTS.NS', 'BALKRISIND.NS', 'APOLLOTYRE.NS',
    'MOTHERSON.NS', 'EXIDEIND.NS', 'MRF.NS',
    
    # Pharma & Healthcare
    'TORNTPHARM.NS', 'AUROPHARMA.NS', 'LUPIN.NS', 'BIOCON.NS', 'ALKEM.NS',
    
    # Consumer & Retail
    'GODREJCP.NS', 'MARICO.NS', 'DABUR.NS', 'COLPAL.NS', 'TRENT.NS',
    'ABFRL.NS', 'JUBLFOOD.NS',
    
    # Infrastructure
    'DLF.NS', 'OBEROIRLTY.NS', 'PRESTIGE.NS', 'GODREJPROP.NS', 'GMRINFRA.NS'
]

# India Smallcap High Volume - 50 stocks
INDIA_SMALLCAP = [
    # PSU & Infrastructure
    'IRCTC.NS', 'RVNL.NS', 'RAILTEL.NS', 'CONCOR.NS', 'HUDCO.NS',
    'NBCC.NS', 'BEML.NS', 'BEL.NS', 'HAL.NS', 'COCHINSHIP.NS',
    'GRSE.NS', 'MAZAGON.NS', 'GESHIP.NS',
    
    # New Age Tech
    'ZOMATO.NS', 'PAYTM.NS', 'NYKAA.NS',
    
    # Renewable Energy
    'SUZLON.NS', 'ADANIGREEN.NS',
    
    # Banking & Finance
    'YESBANK.NS', 'IIFL.NS', 'ICICIGI.NS', 'SBICARD.NS',
    'HDFCAMC.NS', 'CDSL.NS', 'CAMS.NS',
    
    # Telecom
    'IDEA.NS',
    
    # Cement
    'ACC.NS', 'AMBUJACEM.NS', 'JKCEMENT.NS', 'RAMCOCEM.NS',
    
    # Chemicals
    'PIDILITIND.NS', 'ATUL.NS', 'DEEPAKNTR.NS', 'SRF.NS',
    
    # Consumer Durables
    'VOLTAS.NS', 'HAVELLS.NS', 'CROMPTON.NS', 'WHIRLPOOL.NS',
    
    # Oil & Gas
    'IGL.NS', 'MGL.NS', 'GAIL.NS', 'IOC.NS',
    
    # Others
    'ZEEL.NS', 'SUNTV.NS', 'LALPATHLAB.NS', 'METROPOLIS.NS'
]

# Complete India Universe (160 stocks)
INDIA_ALL = list(set(INDIA_NIFTY_50 + INDIA_MIDCAP + INDIA_SMALLCAP))

# US Stocks - 100 stocks
US_MEGA_CAP = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'BRK-B',
    'JPM', 'JNJ', 'V', 'PG', 'UNH', 'HD', 'MA', 'XOM', 'CVX', 'LLY',
    'AVGO', 'WMT', 'PFE', 'KO', 'PEP', 'COST', 'ABBV', 'MRK', 'CSCO'
]

US_TECH = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA',
    'NFLX', 'INTC', 'AMD', 'CRM', 'ADBE', 'ORCL', 'QCOM',
    'AVGO', 'TXN', 'AMAT', 'LRCX', 'KLAC', 'SNPS', 'CDNS',
    'MRVL', 'MU', 'ASML', 'NOW', 'PANW', 'SNOW', 'DDOG'
]

US_FINANCE = [
    'JPM', 'BAC', 'WFC', 'C', 'GS', 'MS', 'BLK', 'SCHW',
    'AXP', 'USB', 'PNC', 'TFC', 'COF', 'BK', 'STT'
]

US_HEALTHCARE = [
    'JNJ', 'UNH', 'PFE', 'ABBV', 'TMO', 'ABT', 'DHR', 'MRK',
    'LLY', 'BMY', 'AMGN', 'GILD', 'CVS', 'CI', 'ISRG'
]

US_CONSUMER = [
    'WMT', 'HD', 'MCD', 'NKE', 'SBUX', 'TGT', 'LOW', 'DIS',
    'CMCSA', 'VZ', 'T', 'PM', 'PEP', 'KO', 'COST'
]

US_ENERGY = [
    'XOM', 'CVX', 'COP', 'SLB', 'EOG', 'MPC', 'PSX', 'VLO'
]

US_ALL = list(set(US_MEGA_CAP + US_TECH + US_FINANCE + US_HEALTHCARE + US_CONSUMER + US_ENERGY))

# Predefined market lists
STOCK_LISTS = {
    'India - All (160 stocks)': INDIA_ALL,
    'India - Nifty 50': INDIA_NIFTY_50,
    'India - Midcap (60 stocks)': INDIA_MIDCAP,
    'India - Smallcap (50 stocks)': INDIA_SMALLCAP,
    'US - All (100 stocks)': US_ALL,
    'US - Tech': US_TECH,
    'US - Finance': US_FINANCE,
    'US - Healthcare': US_HEALTHCARE,
    'US - Consumer': US_CONSUMER,
    'US - Energy': US_ENERGY,
}

# Sector-wise lists for India
INDIA_SECTORS = {
    'Banking': [
        'HDFCBANK.NS', 'ICICIBANK.NS', 'SBIN.NS', 'KOTAKBANK.NS', 'AXISBANK.NS',
        'INDUSINDBK.NS', 'BANKBARODA.NS', 'FEDERALBNK.NS', 'PNB.NS', 'CANBK.NS',
        'IDFCFIRSTB.NS', 'RBLBANK.NS', 'BANDHANBNK.NS', 'YESBANK.NS'
    ],
    'IT': [
        'TCS.NS', 'INFY.NS', 'WIPRO.NS', 'HCLTECH.NS', 'TECHM.NS',
        'LTIM.NS', 'LTTS.NS', 'PERSISTENT.NS', 'COFORGE.NS', 'MPHASIS.NS'
    ],
    'Pharma': [
        'SUNPHARMA.NS', 'DRREDDY.NS', 'CIPLA.NS', 'DIVISLAB.NS',
        'TORNTPHARM.NS', 'AUROPHARMA.NS', 'LUPIN.NS', 'BIOCON.NS', 'ALKEM.NS'
    ],
    'Auto': [
        'MARUTI.NS', 'TATAMOTORS.NS', 'M&M.NS', 'EICHERMOT.NS', 'HEROMOTOCO.NS',
        'BAJAJ-AUTO.NS', 'ASHOKLEY.NS', 'ESCORTS.NS', 'APOLLOTYRE.NS'
    ],
    'Metals': [
        'TATASTEEL.NS', 'HINDALCO.NS', 'JSWSTEEL.NS', 'SAIL.NS',
        'JINDALSTEL.NS', 'VEDL.NS', 'NMDC.NS', 'HINDZINC.NS', 'NATIONALUM.NS'
    ],
    'Energy': [
        'RELIANCE.NS', 'ONGC.NS', 'BPCL.NS', 'IOC.NS', 'GAIL.NS',
        'NTPC.NS', 'POWERGRID.NS', 'COALINDIA.NS', 'TATAPOWER.NS', 'ADANIPOWER.NS'
    ],
    'FMCG': [
        'HINDUNILVR.NS', 'ITC.NS', 'NESTLEIND.NS', 'BRITANNIA.NS',
        'GODREJCP.NS', 'MARICO.NS', 'DABUR.NS', 'COLPAL.NS', 'TATACONSUM.NS'
    ],
}


def get_stock_list(market_name):
    """Get stock list by market name"""
    return STOCK_LISTS.get(market_name, INDIA_NIFTY_50)


def get_all_markets():
    """Get all available market names"""
    return list(STOCK_LISTS.keys())


def add_custom_stocks(base_list, custom_tickers):
    """Add custom stocks to base list"""
    if isinstance(custom_tickers, str):
        custom_tickers = [t.strip() for t in custom_tickers.split(',') if t.strip()]
    
    combined = list(set(base_list + custom_tickers))
    return combined


def get_stock_count(market_name):
    """Get count of stocks in a market"""
    return len(STOCK_LISTS.get(market_name, []))
