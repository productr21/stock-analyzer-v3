# 🚀 Advanced Stock Analyzer

## Overview

The Advanced Stock Analyzer is a comprehensive tool that combines multiple analysis techniques to identify stocks with high return potential (minimum 2% returns). It analyzes candlestick patterns over 1-3 month periods and provides aggregated recommendations based on multiple factors.

## 🎯 Key Features

### 1. **Candlestick Pattern Analysis**
- Analyzes 1-3 month candlestick patterns
- Identifies bullish patterns: Bullish Engulfing, Hammer, Morning Star
- Identifies bearish patterns: Bearish Engulfing, Shooting Star, Evening Star
- Detects neutral patterns: Doji
- Provides pattern strength scoring (0-100)

### 2. **Technical Analysis**
- **RSI (Relative Strength Index)**: Identifies overbought/oversold conditions
- **MACD**: Detects momentum and trend changes
- **Moving Averages**: SMA 20, SMA 50, EMA 12, EMA 26
- **Bollinger Bands**: Identifies volatility and price extremes
- **ATR (Average True Range)**: Measures volatility for stop-loss calculation
- **Volume Analysis**: Compares current volume to average

### 3. **Sentiment Analysis** (Optional)
- News sentiment from yfinance news feed
- TextBlob-based sentiment scoring
- Aggregates multiple news sources

### 4. **Fundamental Analysis** (Optional)
- P/E Ratio, PEG Ratio, Price-to-Book
- ROE, Profit Margin, Revenue Growth
- Debt-to-Equity ratio
- Dividend Yield
- Beta (volatility measure)

### 5. **Insider Trading Analysis** (Optional)
- Tracks insider buy/sell transactions
- Identifies patterns in insider activity
- Provides signals based on insider confidence

### 6. **Return Prediction**
- Calculates expected minimum return (Target 1: 2%)
- Calculates expected maximum return (Target 3: 10%)
- Provides intermediate targets
- Sets stop-loss levels based on ATR

### 7. **Aggregated Scoring**
- **Technical Score**: 60% weight
- **Candlestick Pattern Score**: 40% weight
- Combined total score (0-100)
- Risk assessment score

## 📊 Analysis Components

### Candlestick Patterns Detected

#### Bullish Patterns
- **Bullish Engulfing** (+15 points): Strong reversal signal
- **Hammer** (+10 points): Potential bottom formation
- **Morning Star** (+20 points): Strong bullish reversal

#### Bearish Patterns
- **Bearish Engulfing** (-15 points): Strong bearish reversal
- **Shooting Star** (-10 points): Potential top formation
- **Evening Star** (-20 points): Strong bearish reversal

#### Neutral Patterns
- **Doji**: Indecision in the market

### Technical Indicators

| Indicator | Weight | Purpose |
|-----------|--------|---------|
| RSI | 30% | Overbought/Oversold detection |
| MACD | 25% | Momentum and trend |
| Moving Averages | 25% | Trend direction |
| Bollinger Bands | 20% | Volatility and extremes |
| Volume | 10% | Confirmation signal |

### Scoring System

**Total Score Calculation:**
```
Total Score = (Technical Score × 0.60) + (Pattern Score × 0.40)
```

**Recommendation Logic:**
- **BUY**: Total Score ≥ 70
- **HOLD**: 50 ≤ Total Score < 70
- **SELL**: Total Score < 50

**Minimum Return Filter:**
- Only stocks with expected minimum return ≥ 2% are included
- Configurable threshold

## 🚀 Quick Start

### Installation

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Required packages:**
- yfinance
- pandas
- numpy
- textblob (optional, for sentiment)
- beautifulsoup4 (optional, for web scraping)
- requests (optional)

### Basic Usage

#### Option 1: Run the Interactive Script
```bash
python run_advanced_analysis.py
```

Follow the prompts to:
1. Select market (India Nifty 50, US Tech, India Midcap, or Custom)
2. Set number of top stocks to display
3. Set minimum return threshold

#### Option 2: Use in Your Code
```python
from advanced_stock_analyzer import AdvancedStockAnalyzer

# Initialize analyzer
analyzer = AdvancedStockAnalyzer()

# Analyze a single stock
result = analyzer.analyze_stock('RELIANCE.NS', period='3mo')

if result:
    print(f"Stock: {result['name']}")
    print(f"Score: {result['total_score']:.1f}/100")
    print(f"Recommendation: {result['recommendation']}")
    print(f"Expected Return: {result['expected_return_min']:.1f}% to {result['expected_return_max']:.1f}%")
    print(f"Candlestick Trend: {result['candlestick_patterns']['trend']}")
```

#### Option 3: Analyze Multiple Stocks
```python
from advanced_stock_analyzer import AdvancedStockAnalyzer

analyzer = AdvancedStockAnalyzer()

# Define your stock list
tickers = ['RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS']

# Analyze with filters
results_df = analyzer.analyze_market(
    tickers=tickers,
    limit=10,           # Top 10 stocks
    min_return=2.0      # Minimum 2% expected return
)

# Display results
print(results_df[['symbol', 'total_score', 'recommendation', 'expected_return_min']])
```

## 📈 Output Format

### Single Stock Analysis
```
Analysis for Reliance Industries Limited
Price: ₹2,450.50
Total Score: 78.5/100
Technical Score: 82.3/100
Pattern Score: 68.0/100
Risk Score: 45.2/100
Recommendation: BUY
Expected Return: 2.15% to 10.50%

Targets:
  T1: ₹2,499.51 (+2.00%)
  T2: ₹2,573.03 (+5.00%)
  T3: ₹2,695.55 (+10.00%)
Stop Loss: ₹2,376.99 (-3.00%)

Candlestick Analysis:
  Trend: BULLISH
  Pattern Strength: 85.0/100
  Bullish Patterns: Bullish Engulfing, Hammer
  
Key Signals:
  • RSI Neutral (58.5)
  • MACD Bullish Crossover
  • Price Above Both MAs - Strong Uptrend
  • High Volume (1.8x avg)
  • Candlestick: BULLISH
```

### Market Analysis Summary
```
Rank   Symbol          Price      Score    Return       Rec
----------------------------------------------------------------------
1      RELIANCE.NS     ₹2450.50   78.5     2.2%-10.5%   BUY
2      TCS.NS          ₹3680.20   76.8     2.0%-10.0%   BUY
3      INFY.NS         ₹1520.80   74.2     2.1%-10.2%   BUY
...

Total Stocks Analyzed: 10
Average Score: 72.3/100
Average Expected Return (Min): 2.18%
Average Expected Return (Max): 10.12%
Average Risk Score: 48.5/100
```

## 🎯 Use Cases

### 1. Swing Trading (1 Week - 1 Month)
```python
analyzer = AdvancedStockAnalyzer()
results = analyzer.analyze_market(
    tickers=indian_stocks,
    limit=10,
    min_return=2.0  # 2% minimum for swing trades
)
```

### 2. Day Trading (Intraday)
```python
# Analyze with shorter period
result = analyzer.analyze_stock('TATASTEEL.NS', period='1mo')
# Focus on technical and pattern scores
if result['technical_score'] > 70 and result['pattern_score'] > 60:
    print(f"Good intraday candidate: {result['symbol']}")
```

### 3. Position Trading (1-3 Months)
```python
results = analyzer.analyze_market(
    tickers=nifty50_stocks,
    limit=15,
    min_return=5.0  # Higher return for longer holding
)
```

### 4. Multi-Market Screening
```python
# Screen across multiple markets
markets = {
    'India': ['RELIANCE.NS', 'TCS.NS', 'INFY.NS'],
    'US': ['AAPL', 'MSFT', 'GOOGL'],
    'HK': ['0700.HK', '9988.HK']
}

all_results = []
for market, tickers in markets.items():
    df = analyzer.analyze_market(tickers, limit=5, min_return=2.0)
    df['market'] = market
    all_results.append(df)

combined = pd.concat(all_results)
```

## 🔧 Configuration

### Adjustable Parameters

#### In `analyze_stock()`
- **period**: Data period ('1mo', '3mo', '6mo', '1y')
  - Recommended: '3mo' for candlestick pattern analysis

#### In `analyze_market()`
- **limit**: Number of top stocks to return (default: 10)
- **min_return**: Minimum expected return % (default: 2.0)

#### In `calculate_targets()`
- **Target 1**: 2% gain (conservative)
- **Target 2**: 5% gain (moderate)
- **Target 3**: 10% gain (aggressive)
- **Stop Loss**: 3% loss (risk management)

### Customizing Weights

Edit the scoring weights in `AdvancedStockAnalyzer`:
```python
# Current weights
weights = {
    'technical': 0.60,    # 60% weight
    'pattern': 0.40       # 40% weight
}
```

## 📊 Understanding the Scores

### Total Score (0-100)
- **90-100**: Exceptional opportunity (rare)
- **80-89**: Strong buy signal
- **70-79**: Good buy signal
- **60-69**: Moderate buy/hold
- **50-59**: Hold/neutral
- **40-49**: Weak/consider selling
- **Below 40**: Sell signal

### Technical Score (0-100)
- Combines RSI, MACD, MA, BB, Volume
- Higher score = stronger technical setup

### Pattern Score (0-100)
- Based on candlestick patterns detected
- Bullish patterns increase score
- Bearish patterns decrease score

### Risk Score (0-100)
- Based on volatility and beta
- **0-30**: Low risk
- **31-60**: Medium risk
- **61-100**: High risk

## 🎓 Best Practices

### 1. **Use Appropriate Time Periods**
- **Day Trading**: 1 month data
- **Swing Trading**: 3 months data (recommended)
- **Position Trading**: 6 months to 1 year data

### 2. **Set Realistic Return Expectations**
- **Conservative**: 2-3% minimum return
- **Moderate**: 3-5% minimum return
- **Aggressive**: 5%+ minimum return

### 3. **Consider Multiple Factors**
- Don't rely solely on total score
- Check candlestick trend alignment
- Verify technical signals
- Review risk score

### 4. **Risk Management**
- Always use stop-loss orders
- Position size based on risk score
- Diversify across multiple stocks

### 5. **Regular Updates**
- Re-analyze stocks daily or weekly
- Market conditions change rapidly
- Update your watchlist regularly

## 🔍 Interpreting Results

### Strong Buy Signals
- Total Score > 75
- Candlestick Trend: BULLISH
- Technical Score > 70
- Multiple bullish patterns
- Expected return > 3%

### Caution Signals
- Conflicting candlestick patterns
- High risk score (>70)
- Bearish technical indicators
- Low volume

### Avoid When
- Total Score < 50
- Candlestick Trend: BEARISH
- Multiple bearish patterns
- Expected return < minimum threshold

## 📝 Example Workflow

### Complete Analysis Workflow
```python
from advanced_stock_analyzer import AdvancedStockAnalyzer
import pandas as pd

# 1. Initialize
analyzer = AdvancedStockAnalyzer()

# 2. Define universe
nifty50 = ['RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS', 
           'ICICIBANK.NS', 'HINDUNILVR.NS', 'BHARTIARTL.NS']

# 3. Screen stocks
results = analyzer.analyze_market(
    tickers=nifty50,
    limit=5,
    min_return=2.5
)

# 4. Filter by criteria
buy_signals = results[
    (results['recommendation'] == 'BUY') &
    (results['total_score'] > 70) &
    (results['risk_score'] < 60)
]

# 5. Review top picks
for idx, stock in buy_signals.iterrows():
    print(f"\n{stock['symbol']}: {stock['name']}")
    print(f"  Score: {stock['total_score']:.1f}")
    print(f"  Return: {stock['expected_return_min']:.1f}% - {stock['expected_return_max']:.1f}%")
    print(f"  Entry: ₹{stock['price']:.2f}")
    print(f"  Target: ₹{stock['target_1']:.2f}")
    print(f"  Stop Loss: ₹{stock['stop_loss']:.2f}")

# 6. Export for tracking
buy_signals.to_csv('watchlist.csv', index=False)
```

## 🚨 Limitations & Disclaimers

### Limitations
1. **Historical Data**: Analysis based on past performance
2. **No Fundamental Deep Dive**: Limited fundamental analysis in base version
3. **No Real-time Data**: Uses delayed data from yfinance
4. **Market Conditions**: Doesn't account for macro events
5. **No Insider Info**: Insider trading data may be limited or delayed

### Disclaimers
⚠️ **This tool is for educational and research purposes only.**
- Not financial advice
- Past performance doesn't guarantee future results
- Always do your own research
- Consult a financial advisor before investing
- Use proper risk management

## 🔄 Updates & Roadmap

### Current Version: 1.0
- Candlestick pattern analysis
- Technical indicators
- Return prediction
- Multi-market support

### Planned Features
- [ ] Real-time data integration
- [ ] Machine learning predictions
- [ ] Social media sentiment (Reddit, Twitter)
- [ ] Merger & acquisition detection
- [ ] Backtesting capabilities
- [ ] Portfolio optimization
- [ ] Alert system

## 📞 Support & Contribution

### Getting Help
- Check existing documentation
- Review example outputs
- Test with sample stocks first

### Contributing
- Report bugs or issues
- Suggest new features
- Improve documentation
- Add new candlestick patterns

## 📚 Additional Resources

### Learning Resources
- **Candlestick Patterns**: Study Japanese candlestick charting
- **Technical Analysis**: Learn RSI, MACD, Bollinger Bands
- **Risk Management**: Position sizing and stop-loss strategies
- **Market Psychology**: Understanding sentiment analysis

### Recommended Reading
- "Japanese Candlestick Charting Techniques" by Steve Nison
- "Technical Analysis of the Financial Markets" by John Murphy
- "A Random Walk Down Wall Street" by Burton Malkiel

---

**Version**: 1.0  
**Last Updated**: 2024  
**License**: MIT  

**Happy Trading! 📈💰**
