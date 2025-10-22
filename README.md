# 📈 Advanced Stock Analyzer V3

An advanced AI-powered stock analysis application with **multi-market support** (India, US, Hong Kong), **wishlist management**, **email notifications**, and **dynamic return calculations**. Identify profitable trading opportunities with comprehensive technical and fundamental analysis.

> **Latest Version: V3** - Use `streamlit run app_advanced_v3.py` to launch the latest version with all features.

## 🎯 Features (V3)

### ✨ New in V3
- **🌍 Multi-Market Support**: India (NSE/BSE), US (NASDAQ/NYSE), Hong Kong (HKEX)
- **💾 Wishlist System**: Save and reload analysis configurations
- **📧 Email Notifications**: Automated alerts before market opens
- **📊 Dynamic Returns**: No artificial 10% cap - calculates realistic targets
- **🏷️ Smart Stock Tags**: Add stocks by name with autocomplete
- **⏰ Market-Aware Timing**: Intelligent scheduling based on market hours
- **📈 Insider Analysis**: Track insider trading activities (India market)

### Multi-Dimensional Analysis
- **Multi-Timeframe Technical Analysis**: Analyzes 15-minute, hourly, and daily candles
- **Sentiment Analysis**: Aggregates sentiment from Twitter and news sources
- **News Analysis**: Scrapes and analyzes news from Economic Times, Moneycontrol, and other sources
- **Fundamental Analysis**: Evaluates company financials, ratios, and health
- **Volume Analysis**: Tracks unusual volume patterns
- **Momentum Indicators**: RSI, MACD, Stochastic, Bollinger Bands, and more

### Smart Recommendations
- **Top 10 Daily Picks**: Automatically ranked by score
- **BUY/HOLD/SELL Signals**: Clear actionable recommendations
- **Risk Scoring**: Comprehensive risk assessment (LOW/MEDIUM/HIGH)
- **Trading Horizon**: Identifies if stock is suitable for day trading, swing trading (1 week), or longer-term holds
- **Target Prices**: Three upside targets (T1, T2, T3) based on technical analysis
- **Stop Loss**: Calculated using ATR (Average True Range) for risk management

### Scoring System
Each stock receives a comprehensive score (0-100) based on:
- **Technical Analysis** (30%): Multi-timeframe trend and momentum
- **Sentiment** (20%): Twitter and news sentiment
- **News Quality** (15%): Recent news volume and sentiment
- **Fundamentals** (20%): Financial health and ratios
- **Volume** (10%): Trading volume patterns
- **Momentum** (5%): Short-term price momentum

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**
```bash
cd windsurf-project
```

2. **Install required packages**
```bash
pip install -r requirements.txt
```

**Note**: If you encounter issues installing `ta-lib`, you may need to install it separately:

**On macOS:**
```bash
brew install ta-lib
pip install ta-lib
```

**On Ubuntu/Debian:**
```bash
sudo apt-get install ta-lib
pip install ta-lib
```

**On Windows:**
Download the appropriate wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#ta-lib) and install it.

3. **Set up API keys (Optional but recommended)**

Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
- **NewsAPI**: Get a free key from [newsapi.org](https://newsapi.org/)
- **Twitter API**: Optional, for enhanced sentiment analysis
- **Alpha Vantage**: Optional, for additional fundamental data

4. **Run the application (V3 - Latest)**
```bash
streamlit run app_advanced_v3.py
```

The application will open in your default browser at `http://localhost:8501`

**Other versions available:**
- `app_advanced_v2.py` - Version 2 (stable)
- `app_advanced.py` - Version 1
- `app.py` - Original version

## 📊 How to Use

### 1. First Time Setup
- On first launch, click **"Run Fresh Analysis"** in the sidebar
- The analysis will take 10-15 minutes as it scans and analyzes multiple stocks
- Results are cached for 15 minutes to improve performance

### 2. View Recommendations
- The main dashboard shows the **Top 10 stock recommendations**
- Each stock card displays:
  - Current price and expected return
  - BUY/HOLD/SELL recommendation
  - Risk level (LOW/MEDIUM/HIGH)
  - Trading horizon (Day Trade, Swing Trade, etc.)
  - Three target prices and stop loss
  - Detailed score breakdown

### 3. Customize Filters
Use the sidebar to adjust:
- **Max Stock Price**: Filter stocks by maximum price (default: ₹500)
- **Min Expected Return**: Minimum return threshold (default: 10%)

### 4. Search Individual Stocks
- Go to the **"Stock Search"** tab
- Enter a stock symbol (e.g., `TATASTEEL.NS`)
- Get instant analysis for that specific stock

### 5. View Analytics
- The **"Analytics"** tab shows:
  - Score distribution across all analyzed stocks
  - Risk vs Return scatter plot
  - Trading horizon distribution

## 🎯 Understanding the Recommendations

### Recommendation Types
- **BUY**: High score (60+) with acceptable risk - Strong buy signal
- **HOLD**: Moderate score (40-60) - Wait and watch
- **SELL**: Low score (<40) - Consider exiting position

### Risk Levels
- **LOW** (0-30): Stable stocks with low volatility and strong fundamentals
- **MEDIUM** (30-60): Moderate risk with balanced risk-reward
- **HIGH** (60-100): Volatile stocks with higher potential but greater risk

### Trading Horizons
- **Day Trade**: High volatility, suitable for intraday trading
- **Swing Trade (1 Week)**: **Preferred option** - Best for 1-week holds
- **Short Term (1 Month)**: Lower volatility, suitable for 1-month holds
- **Long Term (3+ Months)**: Strong fundamentals for longer-term investment

### Target Prices
- **Target 1**: Conservative target (1.5x ATR)
- **Target 2**: Moderate target (2.5x ATR)
- **Target 3**: Aggressive target (3.5x ATR)
- **Stop Loss**: Risk management level (1.5x ATR below entry)

## 🔧 Configuration

Edit `config.py` to customize:
- Stock screening parameters
- Technical indicator settings
- Scoring weights
- Risk thresholds
- Cache duration

## 📁 Project Structure

```
windsurf-project/
├── app.py                          # Main Streamlit dashboard
├── stock_analyzer.py               # Core analysis engine
├── config.py                       # Configuration settings
├── database.py                     # SQLite database handler
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── README.md                       # This file
└── utils/
    ├── stock_data.py              # Stock data fetching
    ├── technical_analysis.py      # Technical indicators
    ├── sentiment_analysis.py      # Sentiment analysis
    ├── news_scraper.py            # News aggregation
    └── fundamental_analysis.py    # Fundamental metrics
```

## 🔍 Data Sources

### Stock Data
- **Yahoo Finance** (via yfinance): Real-time and historical price data

### News Sources
- Economic Times
- Moneycontrol
- Business Standard
- NewsAPI (if configured)

### Sentiment Sources
- Twitter/X (if API configured)
- News article sentiment
- Investor forum discussions

## ⚠️ Important Notes

### Limitations
1. **First Analysis Takes Time**: Initial scan of 100+ stocks takes 10-15 minutes
2. **API Rate Limits**: Some data sources have rate limits
3. **Market Hours**: Best results during market hours (9:15 AM - 3:30 PM IST)
4. **Data Accuracy**: Relies on third-party data sources

### Best Practices
1. **Run Analysis Daily**: Fresh analysis every morning before market opens
2. **Verify Manually**: Always verify recommendations with your own research
3. **Risk Management**: Never invest more than you can afford to lose
4. **Diversification**: Don't put all capital in one stock
5. **Stop Loss**: Always use the recommended stop loss

## 🛠️ Troubleshooting

### Common Issues

**1. "No module named 'ta'"**
```bash
pip install ta
```

**2. "TA-Lib installation failed"**
- Install TA-Lib system library first (see installation instructions above)

**3. "No stocks found"**
- Check your internet connection
- Verify stock symbols are correct (should end with .NS for NSE)
- Try adjusting filters in the sidebar

**4. "Analysis taking too long"**
- First-time analysis is slow (10-15 minutes)
- Subsequent runs use cached data (15-minute cache)
- Reduce the number of stocks in `utils/stock_data.py`

**5. "News API errors"**
- News scraping works without API keys
- Add NEWS_API_KEY to .env for better results

## 📈 Performance Tips

1. **Use API Keys**: Configure NewsAPI for better news coverage
2. **Adjust Cache**: Increase `CACHE_DURATION_MINUTES` in config.py
3. **Filter Stocks**: Reduce the stock list in `utils/stock_data.py` for faster analysis
4. **Run Overnight**: Schedule analysis to run overnight for morning results

## 🤝 Contributing

This is a personal investment tool. Feel free to:
- Fork and customize for your needs
- Add new data sources
- Improve analysis algorithms
- Add new technical indicators

## ⚖️ Disclaimer

**This application is for educational and informational purposes only.**

- Not financial advice
- Past performance doesn't guarantee future results
- Always do your own research (DYOR)
- Consult a financial advisor before making investment decisions
- The creators are not responsible for any financial losses

## 📝 License

This project is provided as-is for personal use.

## 🙏 Acknowledgments

- **yfinance**: Stock data
- **TA-Lib**: Technical analysis
- **Streamlit**: Web framework
- **NewsAPI**: News aggregation
- Indian stock market community

---

**Happy Investing! 📈💰**

*Remember: The stock market involves risk. Only invest what you can afford to lose.*
