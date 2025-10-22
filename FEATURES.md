# 📋 Feature Documentation

Detailed documentation of all features in the Indian Stock Analyzer.

## 🎯 Core Features

### 1. Stock Screening
- **Price Filter**: Automatically filters stocks under ₹500 (configurable)
- **Reputation Filter**: Focuses on NIFTY 500 stocks for reliability
- **Return Filter**: Only shows stocks with 10%+ expected return potential
- **Liquidity Filter**: Ensures adequate trading volume

### 2. Multi-Timeframe Technical Analysis

#### 15-Minute Candles
- **Purpose**: Intraday momentum and entry timing
- **Indicators**: RSI, MACD, Stochastic
- **Use Case**: Day trading signals

#### Hourly Candles
- **Purpose**: Short-term trend confirmation
- **Indicators**: EMA crossovers, volume analysis
- **Use Case**: Swing trade entry/exit points

#### Daily Candles
- **Purpose**: Primary trend analysis
- **Indicators**: All major indicators including SMA 50/200
- **Use Case**: Overall trend direction and targets

### 3. Technical Indicators

#### Trend Indicators
- **EMA (9, 21)**: Short-term trend
- **SMA (50, 200)**: Long-term trend
- **MACD**: Momentum and trend changes
- **Moving Average Crossovers**: Buy/sell signals

#### Momentum Indicators
- **RSI (14)**: Overbought/oversold conditions
  - < 30: Oversold (potential buy)
  - > 70: Overbought (potential sell)
- **Stochastic Oscillator**: Momentum confirmation
- **MACD Histogram**: Momentum strength

#### Volatility Indicators
- **Bollinger Bands**: Volatility and price extremes
- **ATR (Average True Range)**: Volatility measurement for stop loss
- **Historical Volatility**: Risk assessment

#### Volume Indicators
- **OBV (On Balance Volume)**: Money flow
- **Volume Ratio**: Unusual volume detection
- **Volume SMA**: Average volume comparison

### 4. Fundamental Analysis

#### Valuation Metrics
- **PE Ratio**: Price to earnings
  - < 15: Undervalued ✓
  - 15-25: Fair value
  - > 25: Overvalued
- **PB Ratio**: Price to book
  - < 1: Undervalued ✓
  - 1-3: Fair value
  - > 3: Premium valuation

#### Profitability Metrics
- **ROE (Return on Equity)**
  - > 20%: Excellent ✓
  - 15-20%: Good
  - 10-15%: Average
  - < 10%: Poor
- **Profit Margin**
  - > 15%: High ✓
  - 10-15%: Good
  - 5-10%: Average
  - < 5%: Low

#### Growth Metrics
- **Revenue Growth**: YoY revenue increase
- **Earnings Growth**: YoY earnings increase
- **Target**: > 20% growth preferred

#### Financial Health
- **Debt to Equity**
  - < 0.5: Low debt ✓
  - 0.5-1: Moderate
  - 1-2: High
  - > 2: Very high (risky)
- **Dividend Yield**: Income potential
- **Beta**: Market correlation and volatility

### 5. Sentiment Analysis

#### Twitter/X Sentiment
- **Method**: VADER + TextBlob combined
- **Sources**: Stock-related tweets
- **Weight**: 40% of sentiment score
- **Scale**: 0-100 (50 = neutral)

#### News Sentiment
- **Method**: NLP analysis of headlines and content
- **Sources**: Economic Times, Moneycontrol, Business Standard
- **Weight**: 60% of sentiment score
- **Factors**: 
  - Sentiment polarity
  - News volume
  - Source credibility

#### Investor Sentiment
- **Sources**: Forums, expert opinions
- **Boost**: 10% weight increase (expert opinions valued higher)

### 6. News Analysis

#### News Sources
1. **Economic Times**: Leading financial news
2. **Moneycontrol**: Market insights
3. **Business Standard**: Corporate news
4. **NewsAPI**: Aggregated global news

#### News Scoring
- **Sentiment**: Positive/negative tone
- **Volume**: Number of recent articles
- **Recency**: Latest 7 days
- **Relevance**: Stock-specific news

### 7. Scoring System

#### Total Score Calculation (0-100)
```
Total Score = 
  Technical (30%) +
  Sentiment (20%) +
  News (15%) +
  Fundamental (20%) +
  Volume (10%) +
  Momentum (5%)
```

#### Component Scores

**Technical Score (30%)**
- Multi-timeframe trend alignment
- Indicator signals
- Support/resistance levels

**Sentiment Score (20%)**
- Twitter sentiment (40%)
- News sentiment (60%)

**News Score (15%)**
- Article sentiment (70%)
- News volume (30%)

**Fundamental Score (20%)**
- Valuation (30%)
- Profitability (30%)
- Growth (25%)
- Financial health (15%)

**Volume Score (10%)**
- Recent vs average volume
- Volume trends

**Momentum Score (5%)**
- RSI, MACD, Stochastic
- Price momentum

### 8. Risk Assessment

#### Risk Score Components (0-100, higher = riskier)

**Volatility Risk (40%)**
- Historical volatility
- ATR percentage
- Price swings

**Debt Risk (30%)**
- Debt to equity ratio
- Interest coverage

**Sentiment Risk (20%)**
- Negative sentiment
- Sentiment volatility

**Beta Risk (10%)**
- Market correlation
- Systematic risk

#### Risk Levels
- **LOW (0-30)**: Conservative, stable stocks
- **MEDIUM (30-60)**: Balanced risk-reward
- **HIGH (60-100)**: Aggressive, volatile stocks

### 9. Target & Stop Loss Calculation

#### Target Prices
- **Target 1**: Current Price + (1.5 × ATR)
  - Conservative target
  - High probability
  
- **Target 2**: Current Price + (2.5 × ATR)
  - Moderate target
  - Medium probability
  
- **Target 3**: Current Price + (3.5 × ATR)
  - Aggressive target
  - Lower probability

#### Stop Loss
- **Formula**: Current Price - (1.5 × ATR)
- **Purpose**: Risk management
- **Adjustment**: Considers support levels

#### Risk-Reward Ratio
```
R:R = (Target 1 - Entry) / (Entry - Stop Loss)
```
- Minimum 1:1.5 preferred
- Higher is better

### 10. Trading Horizon Determination

#### Day Trade
- **Criteria**: 
  - High volatility (> 40%)
  - Bullish hourly trend
  - Strong intraday momentum
- **Duration**: Same day
- **Risk**: High

#### Swing Trade (1 Week) ⭐ PREFERRED
- **Criteria**:
  - Medium volatility (20-40%)
  - Aligned hourly + daily trends
  - Good risk-reward ratio
- **Duration**: 3-7 days
- **Risk**: Medium

#### Short Term (1 Month)
- **Criteria**:
  - Low volatility (< 20%)
  - Strong daily trend
  - Good fundamentals
- **Duration**: 1-4 weeks
- **Risk**: Low-Medium

#### Long Term (3+ Months)
- **Criteria**:
  - Very low volatility
  - Excellent fundamentals
  - Strong sector outlook
- **Duration**: 3+ months
- **Risk**: Low

### 11. Recommendations

#### BUY Signal
- **Criteria**:
  - Total score ≥ 60
  - Risk score < 70
  - OR Total score ≥ 70 (regardless of risk)
- **Action**: Enter position
- **Confidence**: High

#### HOLD Signal
- **Criteria**:
  - Total score 40-60
  - Mixed signals
- **Action**: Wait or maintain position
- **Confidence**: Medium

#### SELL Signal
- **Criteria**:
  - Total score < 40
  - High risk with low return
- **Action**: Exit or avoid
- **Confidence**: High

## 🔧 Customization Options

### Configuration (config.py)

```python
# Stock Screening
MAX_STOCK_PRICE = 500  # Maximum price
MIN_RETURN_THRESHOLD = 10  # Minimum return %
TOP_RECOMMENDATIONS = 10  # Number of picks

# Scoring Weights (must total 100)
WEIGHTS = {
    'technical_score': 30,
    'sentiment_score': 20,
    'news_score': 15,
    'fundamental_score': 20,
    'volume_score': 10,
    'momentum_score': 5
}

# Technical Indicators
RSI_PERIOD = 14
MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9
BB_PERIOD = 20
BB_STD = 2

# Cache
CACHE_DURATION_MINUTES = 15
```

## 📊 Dashboard Features

### Main Dashboard
- Top 10 recommendations
- Summary metrics
- Individual stock cards
- Score breakdowns
- Visual charts

### Stock Search
- Individual stock analysis
- Real-time data
- Detailed breakdown

### Analytics
- Score distribution
- Risk vs return scatter
- Trading horizon pie chart
- Market overview

## 🔄 Data Updates

### Real-time Data
- Stock prices (Yahoo Finance)
- Market data
- Volume information

### Daily Updates
- News articles (last 7 days)
- Sentiment analysis
- Fundamental data

### Cached Data
- Analysis results (15 minutes)
- Technical indicators
- Calculated scores

## 🎓 Best Practices

### Using the Analyzer
1. Run analysis before market opens
2. Review top 10 recommendations
3. Check individual score breakdowns
4. Verify news and sentiment
5. Set alerts for targets/stop loss

### Risk Management
1. Never skip stop loss
2. Position sizing based on risk score
3. Diversify across multiple stocks
4. Don't invest more than you can lose

### Entry/Exit Strategy
1. Enter near support levels
2. Use limit orders
3. Scale in/out of positions
4. Follow the recommended horizon
5. Book partial profits at targets

## 🚀 Advanced Features

### Batch Analysis
- Analyze 100+ stocks automatically
- Filter and rank
- Export to CSV

### Historical Tracking
- Store analysis results
- Track performance
- Compare predictions vs actual

### Custom Alerts
- Price targets reached
- Stop loss triggered
- Score changes

## 📈 Performance Metrics

### Accuracy Indicators
- Expected return vs actual
- Recommendation success rate
- Risk assessment accuracy

### Tracking
- Database stores all analyses
- Historical comparison
- Performance review

---

**Note**: This is an analytical tool. Always combine with your own research and risk assessment.
