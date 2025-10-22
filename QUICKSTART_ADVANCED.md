# Quick Start Guide - Advanced Stock Analyzer

## Installation

```bash
# Install required packages
pip install yfinance pandas numpy textblob beautifulsoup4 requests
```

## Usage Options

### Option 1: Interactive Mode (Easiest)

```bash
python3 run_advanced_analysis.py
```

Then follow the prompts to select market and parameters.

### Option 2: Quick Test

```bash
# Test with a single stock
python3 advanced_stock_analyzer.py
```

### Option 3: Custom Script

Create a file `my_analysis.py`:

```python
from advanced_stock_analyzer import AdvancedStockAnalyzer

analyzer = AdvancedStockAnalyzer()

# Analyze Indian stocks
indian_stocks = ['RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS']
results = analyzer.analyze_market(indian_stocks, limit=5, min_return=2.0)

print(results[['symbol', 'total_score', 'recommendation', 'expected_return_min']])
```

Run it:
```bash
python3 my_analysis.py
```

## Key Features

1. **Candlestick Patterns**: Detects Bullish Engulfing, Hammer, Morning Star, etc.
2. **Technical Indicators**: RSI, MACD, Moving Averages, Bollinger Bands
3. **Return Targets**: T1 (2%), T2 (5%), T3 (10%)
4. **Stop Loss**: Automatic calculation based on ATR
5. **Minimum Return Filter**: Only shows stocks with 2%+ expected return

## Output Example

```
Analysis for Reliance Industries Limited
Price: Rs 2,450.50
Total Score: 78.5/100
Recommendation: BUY
Expected Return: 2.15% to 10.50%

Targets:
  T1: Rs 2,499.51 (+2.00%)
  T2: Rs 2,573.03 (+5.00%)
  T3: Rs 2,695.55 (+10.00%)
Stop Loss: Rs 2,376.99 (-3.00%)
```

## Next Steps

1. Read the full documentation: `ADVANCED_ANALYZER_README.md`
2. Customize stock lists in `run_advanced_analysis.py`
3. Adjust minimum return threshold as needed
4. Export results to CSV for tracking
