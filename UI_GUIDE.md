# 🎨 Advanced Stock Analyzer - UI Guide

## 🚀 Quick Start

### Launch the UI
```bash
streamlit run app_advanced.py
```

The UI will open in your browser at `http://localhost:8501`

---

## 📱 UI Features

### 🎯 Two Analysis Modes

#### 1. Single Stock Analysis
- Analyze one stock in detail
- View candlestick charts
- See all technical indicators
- Get price targets and stop loss
- View candlestick patterns

#### 2. Market Screening
- Screen multiple stocks at once
- Filter by minimum return (default: 2%)
- Get top N stocks (configurable)
- Compare stocks side-by-side
- Export results to CSV

---

## 🖥️ UI Layout

### Sidebar (Left)
- **Analysis Mode Selection**
  - Single Stock Analysis
  - Market Screening

- **Single Stock Settings**
  - Stock ticker input
  - Analysis period selector
  - Analyze button

- **Market Screening Settings**
  - Market selection dropdown
  - Custom ticker input
  - Number of stocks slider
  - Minimum return slider
  - Screen button

### Main Area (Right)
- **Results Display**
  - Stock information
  - Score metrics
  - Price targets
  - Candlestick patterns
  - Technical signals
  - Interactive charts

---

## 📊 Single Stock Analysis View

### What You See:

1. **Header Section**
   - Company name
   - Stock symbol

2. **Main Metrics (4 columns)**
   - Current Price
   - Total Score (0-100)
   - Recommendation (BUY/HOLD/SELL)
   - Risk Score

3. **Score Breakdown**
   - Technical Score
   - Pattern Score
   - Expected Return Range

4. **Price Targets**
   - Target 1 (2% gain)
   - Target 2 (5% gain)
   - Target 3 (10% gain)
   - Stop Loss (3% loss)

5. **Candlestick Pattern Analysis**
   - Trend (BULLISH/BEARISH/NEUTRAL)
   - Pattern Strength
   - Identified Patterns

6. **Key Signals**
   - RSI status
   - MACD signals
   - Moving average positions
   - Volume analysis
   - And more...

7. **Interactive Chart**
   - Candlestick chart
   - Moving averages (SMA 20, SMA 50)
   - Zoom and pan controls

---

## 🌍 Market Screening View

### What You See:

1. **Summary Metrics**
   - Average Score
   - Average Min Return
   - Average Max Return
   - Number of BUY signals

2. **Results Table**
   - Symbol
   - Company Name
   - Current Price
   - Total Score
   - Recommendation
   - Expected Returns
   - Risk Score

3. **Detailed View Selector**
   - Dropdown to select any stock
   - Button to view full analysis
   - Shows complete analysis below

4. **Export Option**
   - Download button for CSV export
   - Includes all analysis data

---

## 🎯 How to Use

### Analyzing a Single Stock

1. **Select Mode**
   - Click "Single Stock Analysis" in sidebar

2. **Enter Ticker**
   - Type stock symbol (e.g., RELIANCE.NS, AAPL)
   - Examples:
     - India: RELIANCE.NS, TCS.NS
     - US: AAPL, MSFT, GOOGL
     - Hong Kong: 0700.HK

3. **Choose Period**
   - Select analysis period (1mo, 3mo, 6mo, 1y)
   - Recommended: 3mo for pattern analysis

4. **Click Analyze**
   - Press "🔍 Analyze Stock" button
   - Wait for analysis to complete
   - View results in main area

### Screening Multiple Stocks

1. **Select Mode**
   - Click "Market Screening" in sidebar

2. **Choose Market**
   - Select from preset markets:
     - India - Nifty 50
     - India - Midcap
     - US - Tech Giants
     - US - Blue Chip
   - Or select "Custom" to enter your own

3. **Set Parameters**
   - Number of top stocks: 5-50 (default: 10)
   - Minimum return: 0-10% (default: 2%)

4. **Click Screen**
   - Press "🚀 Screen Market" button
   - Watch progress bar
   - View results when complete

5. **Explore Results**
   - Review summary metrics
   - Browse results table
   - Select stock for detailed view
   - Download CSV if needed

---

## 💡 Tips & Tricks

### For Best Results

1. **Use 3-month period** for candlestick pattern analysis
2. **Set realistic minimum returns** (2-3% is good for screening)
3. **Check multiple signals** - don't rely on score alone
4. **View detailed analysis** for stocks you're interested in
5. **Export results** to track over time

### Understanding Colors

- 🟢 **Green**: Positive signals, BUY recommendations
- 🔴 **Red**: Negative signals, SELL recommendations
- 🟡 **Yellow**: Neutral signals, HOLD recommendations

### Score Interpretation

- **90-100**: Exceptional (rare)
- **80-89**: Strong buy
- **70-79**: Good buy
- **60-69**: Moderate
- **50-59**: Hold/neutral
- **Below 50**: Weak/sell

---

## 📱 UI Components

### Interactive Elements

1. **Text Inputs**
   - Stock ticker entry
   - Custom ticker list

2. **Dropdowns**
   - Market selection
   - Period selection
   - Stock selection for detailed view

3. **Sliders**
   - Number of stocks
   - Minimum return threshold

4. **Buttons**
   - Analyze Stock
   - Screen Market
   - Show Detailed Analysis
   - Download CSV

5. **Charts**
   - Interactive candlestick charts
   - Zoom, pan, hover for details

---

## 🎨 Visual Features

### Color-Coded Recommendations
- **BUY**: Green, large font
- **HOLD**: Orange, large font
- **SELL**: Red, large font

### Pattern Indicators
- **Bullish Patterns**: Green text
- **Bearish Patterns**: Red text
- **Neutral Patterns**: Gray text

### Score Cards
- Background colored boxes
- Large, easy-to-read numbers
- Delta indicators for changes

---

## 📊 Market Presets

### India - Nifty 50
Top 20 stocks from Nifty 50 index:
- RELIANCE.NS, TCS.NS, HDFCBANK.NS, etc.

### India - Midcap
Popular midcap stocks:
- TATASTEEL.NS, SAIL.NS, COALINDIA.NS, etc.

### US - Tech Giants
Major tech companies:
- AAPL, MSFT, GOOGL, AMZN, NVDA, etc.

### US - Blue Chip
Established US companies:
- JPM, JNJ, V, PG, UNH, etc.

### Custom
Enter your own comma-separated list:
```
RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS
```

---

## 🔧 Troubleshooting

### UI Won't Load
```bash
# Make sure streamlit is installed
pip install streamlit

# Run the app
streamlit run app_advanced.py
```

### "Module not found" Error
```bash
# Install required packages
pip install yfinance pandas numpy plotly streamlit
```

### No Data for Stock
- Check ticker format (add .NS for India, .HK for Hong Kong)
- Verify stock symbol is correct
- Try different period

### Slow Performance
- Reduce number of stocks in screening
- Use shorter analysis period
- Close other browser tabs

---

## 📥 Export Features

### CSV Export
When screening markets, you can download results as CSV:

**Includes:**
- Symbol
- Company Name
- Price
- All Scores
- Recommendation
- Expected Returns
- Targets
- Stop Loss
- Risk Score
- Signals
- Pattern Information

**File Format:**
```
stock_analysis_YYYYMMDD_HHMMSS.csv
```

---

## 🎯 Example Workflows

### Workflow 1: Morning Stock Screening
1. Launch UI: `streamlit run app_advanced.py`
2. Select "Market Screening"
3. Choose "India - Nifty 50"
4. Set minimum return: 2%
5. Click "Screen Market"
6. Review top 10 stocks
7. Select interesting stocks for detailed view
8. Download CSV for tracking

### Workflow 2: Analyzing Specific Stock
1. Launch UI
2. Select "Single Stock Analysis"
3. Enter ticker: RELIANCE.NS
4. Choose period: 3mo
5. Click "Analyze Stock"
6. Review all metrics
7. Check candlestick patterns
8. View interactive chart
9. Note targets and stop loss

### Workflow 3: Pattern-Based Trading
1. Launch UI
2. Select "Market Screening"
3. Choose market or custom list
4. Set minimum return: 2%
5. Screen market
6. Look for stocks with:
   - Bullish candlestick patterns
   - High pattern strength
   - BUY recommendation
7. View detailed analysis
8. Plan entries based on patterns

---

## 🎨 UI vs Terminal

### UI Advantages
✅ Visual interface  
✅ Interactive charts  
✅ Easy comparison  
✅ Point-and-click  
✅ Color-coded signals  
✅ Progress indicators  
✅ Export buttons  

### Terminal Advantages
✅ Faster for batch processing  
✅ Scriptable/automatable  
✅ Lower resource usage  
✅ SSH-friendly  

### Use Both!
- **UI**: For exploration and visual analysis
- **Terminal**: For automation and scripting

---

## 🚀 Getting Started Checklist

- [ ] Install dependencies: `pip install streamlit yfinance pandas numpy plotly`
- [ ] Launch UI: `streamlit run app_advanced.py`
- [ ] Try single stock analysis with RELIANCE.NS
- [ ] Try market screening with India - Nifty 50
- [ ] View detailed analysis for a stock
- [ ] Export results to CSV
- [ ] Explore interactive charts
- [ ] Customize parameters (period, min return)

---

## 📞 Quick Commands

```bash
# Launch UI
streamlit run app_advanced.py

# Launch on specific port
streamlit run app_advanced.py --server.port 8502

# Launch and auto-open browser
streamlit run app_advanced.py --server.headless false
```

---

## ⚠️ Important Notes

### Data Source
- Uses yfinance for data
- May have delays (not real-time)
- Historical data only

### Disclaimer
- For educational purposes only
- Not financial advice
- Always do your own research
- Use proper risk management

---

**Enjoy your new UI! 🎉📈**

For terminal version, use: `python3 run_advanced_analysis.py`
