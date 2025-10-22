# 🌟 Expanded Stock Universe Guide

## 🎉 What's New

Your stock analyzer now analyzes **160+ stocks** instead of just 20!

### Stock Coverage

| Market | Stocks | Description |
|--------|--------|-------------|
| **India - All** | 160 | Complete universe (Large + Mid + Small cap) |
| **India - Nifty 50** | 50 | Large cap stocks |
| **India - Midcap** | 60 | Mid cap stocks with good liquidity |
| **India - Smallcap** | 50 | Small cap high-volume stocks |
| **US - All** | 100 | Complete US universe |
| **US - Tech** | 28 | Technology sector |
| **US - Finance** | 15 | Financial sector |
| **US - Healthcare** | 15 | Healthcare sector |
| **US - Consumer** | 15 | Consumer goods |
| **US - Energy** | 8 | Energy sector |

---

## 🎯 Why More Stocks?

### Better Swing Trading Opportunities
- **Small/Mid caps** often show better swing movements
- **More volatility** = More 2-10% opportunities
- **Sector diversity** = Find opportunities in any market condition
- **Hidden gems** = Discover undervalued stocks

### Comprehensive Coverage
- Large caps: Stability and reliability
- Mid caps: Growth potential
- Small caps: High returns, higher risk

---

## 🚀 How to Use

### Option 1: Web UI (Easiest)

```bash
streamlit run app_advanced.py
```

**Features:**
1. **Select from 160+ stocks**
   - Choose "India - All (160 stocks)"
   - Or any other market

2. **Add Your Own Stocks**
   - Check "➕ Add custom stocks to this list"
   - Enter tickers: `STOCK1.NS, STOCK2.NS`
   - System combines them automatically

3. **Custom Only Mode**
   - Select "Custom Only"
   - Enter only your stocks
   - Analyze just your watchlist

**Example Workflow:**
```
1. Select "India - All (160 stocks)"
2. Check "Add custom stocks"
3. Add: "IRCTC.NS, ZOMATO.NS, PAYTM.NS"
4. Total: 163 stocks
5. Set min return: 2%
6. Click "Screen Market"
```

### Option 2: Terminal

```bash
python3 run_advanced_analysis.py
```

**New Options:**
```
Available Markets:
1. INDIA_ALL (160 stocks - All caps)
2. INDIA_NIFTY50 (50 stocks - Large cap)
3. INDIA_MIDCAP (60 stocks - Mid cap)
4. INDIA_SMALLCAP (50 stocks - Small cap)
5. US_ALL (100 stocks - All sectors)
6. US_TECH (Tech stocks)
7. Custom (Enter your own tickers)
8. Add to existing list (Select market + add custom)
```

**Example: Analyze All 160 Indian Stocks**
```
Select market: 1
Number of stocks: 20
Min return: 2.0%
```

**Example: Add Custom Stocks**
```
Select market: 8
Base market: 1 (INDIA_ALL)
Additional tickers: IRCTC.NS, ZOMATO.NS, PAYTM.NS
```

---

## 📊 Stock Categories

### India - Large Cap (Nifty 50)
**Characteristics:**
- High liquidity
- Lower volatility
- Stable returns
- Good for conservative trading

**Examples:**
- RELIANCE.NS, TCS.NS, HDFCBANK.NS
- INFY.NS, HINDUNILVR.NS, ICICIBANK.NS

### India - Midcap (60 stocks)
**Characteristics:**
- Moderate liquidity
- Good volatility for swings
- Growth potential
- **Best for 2-5% swings**

**Sectors Covered:**
- Banking: BANKBARODA.NS, FEDERALBNK.NS, PNB.NS
- Metals: SAIL.NS, JINDALSTEL.NS, VEDL.NS
- Power: TATAPOWER.NS, ADANIPOWER.NS, NHPC.NS
- Auto: ASHOKLEY.NS, ESCORTS.NS, APOLLOTYRE.NS
- Pharma: TORNTPHARM.NS, AUROPHARMA.NS, LUPIN.NS

### India - Smallcap (50 stocks)
**Characteristics:**
- High volatility
- **Best for 5-10% swings**
- Higher risk, higher reward
- Good liquidity selected

**Categories:**
- **PSU**: IRCTC.NS, RVNL.NS, RAILTEL.NS, BEL.NS, HAL.NS
- **New Age**: ZOMATO.NS, PAYTM.NS, NYKAA.NS
- **Renewable**: SUZLON.NS, ADANIGREEN.NS
- **Finance**: SBICARD.NS, HDFCAMC.NS, CDSL.NS

---

## 🎯 Finding Swing Opportunities

### Strategy 1: Screen All 160 Stocks
```bash
# UI
1. Select "India - All (160 stocks)"
2. Set min return: 2%
3. Get top 20 opportunities

# Terminal
1. Select market: 1 (INDIA_ALL)
2. Top stocks: 20
3. Min return: 2%
```

**Result:** Best 20 stocks from entire universe

### Strategy 2: Focus on Midcaps
```bash
# UI
1. Select "India - Midcap (60 stocks)"
2. Set min return: 3%
3. Get top 10

# Terminal
1. Select market: 3 (INDIA_MIDCAP)
2. Top stocks: 10
3. Min return: 3%
```

**Result:** Best midcap swing opportunities

### Strategy 3: Smallcap High Returns
```bash
# UI
1. Select "India - Smallcap (50 stocks)"
2. Set min return: 5%
3. Get top 5

# Terminal
1. Select market: 4 (INDIA_SMALLCAP)
2. Top stocks: 5
3. Min return: 5%
```

**Result:** Aggressive swing trades

### Strategy 4: Custom Watchlist + Universe
```bash
# UI
1. Select "India - All (160 stocks)"
2. Check "Add custom stocks"
3. Add your favorites
4. Screen combined list

# Terminal
1. Select market: 8
2. Base: INDIA_ALL
3. Add: YOUR_STOCKS
```

**Result:** Your watchlist + best from universe

---

## 💡 Best Practices

### For Swing Trading (1 Week - 1 Month)

**Recommended Settings:**
- **Market**: India - All (160 stocks) or Midcap
- **Min Return**: 2-3%
- **Top Stocks**: 10-20
- **Period**: 3 months

**Why:**
- More stocks = More opportunities
- Midcaps show better swings
- 2-3% is realistic for swings

### For Aggressive Trading

**Recommended Settings:**
- **Market**: India - Smallcap (50 stocks)
- **Min Return**: 5%
- **Top Stocks**: 5-10
- **Period**: 3 months

**Why:**
- Smallcaps more volatile
- Higher return potential
- Fewer picks = Better focus

### For Conservative Trading

**Recommended Settings:**
- **Market**: India - Nifty 50
- **Min Return**: 2%
- **Top Stocks**: 10
- **Period**: 3 months

**Why:**
- Large caps more stable
- Lower risk
- Good liquidity

---

## 📈 Example Results

### Screening 160 Stocks
```
Analyzing 160 stocks...
Found 45 stocks with 2%+ expected return
Top 20 displayed:

1. SMALLCAP_STOCK1: 8.5% expected return
2. MIDCAP_STOCK1: 7.2% expected return
3. NIFTY_STOCK1: 5.8% expected return
...
```

### Adding Custom Stocks
```
Base: India - All (160 stocks)
Custom: IRCTC.NS, ZOMATO.NS, PAYTM.NS
Total: 163 stocks

Your custom stocks in results:
- IRCTC.NS: Rank 5, 6.5% return
- ZOMATO.NS: Rank 12, 4.2% return
- PAYTM.NS: Not in top 20
```

---

## 🎨 UI Features

### Market Selection
- **Dropdown**: Choose from 10+ markets
- **Stock Count**: Shows number of stocks
- **Success Indicator**: Green checkmark when selected

### Custom Stock Addition
- **Checkbox**: "➕ Add custom stocks to this list"
- **Text Area**: Enter comma-separated tickers
- **Live Count**: Shows total stocks (base + custom)
- **Expandable List**: View added stocks

### Custom Only Mode
- **Select**: "Custom Only" from dropdown
- **Enter**: Your complete list
- **Analyze**: Only your stocks

---

## 🔧 Configuration

### Adding More Stocks

Edit `stock_universe.py`:

```python
# Add to INDIA_SMALLCAP
INDIA_SMALLCAP = [
    'IRCTC.NS', 'RVNL.NS', ...
    'YOUR_STOCK1.NS',  # Add here
    'YOUR_STOCK2.NS',  # Add here
]

# Or create new category
INDIA_YOUR_CATEGORY = [
    'STOCK1.NS', 'STOCK2.NS', ...
]

# Add to STOCK_LISTS
STOCK_LISTS = {
    ...
    'India - Your Category': INDIA_YOUR_CATEGORY,
}
```

---

## 📊 Stock Universe Breakdown

### India (160 stocks)

**Nifty 50 (50 stocks):**
- Banking: 8 stocks
- IT: 7 stocks
- Auto: 5 stocks
- Pharma: 5 stocks
- Energy: 6 stocks
- FMCG: 7 stocks
- Others: 12 stocks

**Midcap (60 stocks):**
- Banking & Finance: 15 stocks
- IT: 5 stocks
- Metals: 7 stocks
- Power: 5 stocks
- Auto: 7 stocks
- Pharma: 5 stocks
- Consumer: 7 stocks
- Infrastructure: 5 stocks
- Others: 4 stocks

**Smallcap (50 stocks):**
- PSU & Infrastructure: 13 stocks
- New Age Tech: 3 stocks
- Renewable Energy: 2 stocks
- Banking & Finance: 7 stocks
- Telecom: 1 stock
- Cement: 4 stocks
- Chemicals: 4 stocks
- Consumer Durables: 4 stocks
- Oil & Gas: 4 stocks
- Others: 8 stocks

### US (100 stocks)

**By Sector:**
- Tech: 28 stocks
- Finance: 15 stocks
- Healthcare: 15 stocks
- Consumer: 15 stocks
- Energy: 8 stocks
- Others: 19 stocks

---

## 🎯 Quick Commands

### Analyze All 160 Indian Stocks
```bash
# UI
streamlit run app_advanced.py
# Select "India - All (160 stocks)"

# Terminal
python3 run_advanced_analysis.py
# Choose option 1
```

### Analyze with Custom Additions
```bash
# UI
streamlit run app_advanced.py
# Select market → Check "Add custom" → Enter tickers

# Terminal
python3 run_advanced_analysis.py
# Choose option 8
```

### Analyze Only Your Stocks
```bash
# UI
streamlit run app_advanced.py
# Select "Custom Only" → Enter your tickers

# Terminal
python3 run_advanced_analysis.py
# Choose option 7
```

---

## 📝 Tips

### Finding Best Swings
1. **Start with All 160 stocks**
2. **Set min return: 2-3%**
3. **Get top 20 results**
4. **Focus on midcaps and smallcaps**
5. **Check candlestick patterns**
6. **Verify with technical signals**

### Managing Large Lists
1. **Use higher min return** to filter
2. **Reduce top stocks** to 10-15
3. **Focus on specific sectors**
4. **Add only high-conviction custom stocks**

### Performance Tips
1. **Fewer stocks = Faster analysis**
2. **Use sector-specific lists** when possible
3. **Cache results** for repeated analysis
4. **Export to CSV** for offline review

---

## ⚠️ Important Notes

### Analysis Time
- **20 stocks**: ~2-3 minutes
- **50 stocks**: ~5-7 minutes
- **100 stocks**: ~10-15 minutes
- **160 stocks**: ~15-25 minutes

### Recommendations
- **For daily screening**: Use 50-100 stocks
- **For deep analysis**: Use 20-30 stocks
- **For quick checks**: Use custom list only

### Data Quality
- All stocks have good liquidity
- Historical data available
- Suitable for technical analysis

---

## 🎉 Summary

✅ **160+ stocks** in India universe  
✅ **100+ stocks** in US universe  
✅ **Custom stock addition** in UI  
✅ **Combine markets + custom** in terminal  
✅ **Better swing opportunities** with mid/small caps  
✅ **Sector-wise categorization**  
✅ **Easy to use** in both UI and terminal  

**Start finding better swing opportunities now!**

```bash
streamlit run app_advanced.py
```

**Happy Trading! 📈💰**
