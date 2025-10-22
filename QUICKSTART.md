# 🚀 Quick Start Guide

Get started with Indian Stock Analyzer in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: If `ta-lib` fails to install, the app will still work with limited functionality. See README.md for platform-specific installation instructions.

## Step 2: Test Your Setup

```bash
python test_setup.py
```

This will verify all packages are installed correctly.

## Step 3: Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Step 4: Run Your First Analysis

1. In the sidebar, click **"Run Fresh Analysis"**
2. Wait 10-15 minutes for the initial scan
3. View your top 10 stock recommendations!

## Optional: Configure API Keys

For better news coverage, add a NewsAPI key:

1. Get a free key from [newsapi.org](https://newsapi.org/)
2. Copy `.env.example` to `.env`
3. Add your key: `NEWS_API_KEY=your_key_here`

## What You'll Get

Each recommendation includes:
- ✅ **BUY/HOLD/SELL** signal
- 📊 **Overall score** (0-100)
- 💰 **Expected return** percentage
- ⚠️ **Risk level** (LOW/MEDIUM/HIGH)
- 🎯 **Three target prices** (T1, T2, T3)
- 🛑 **Stop loss** level
- 📈 **Trading horizon** (Day/Swing/Short/Long term)
- 📉 **Detailed analysis** breakdown

## Understanding Your Results

### Score Breakdown
- **70-100**: Strong BUY candidates
- **50-70**: Moderate BUY or HOLD
- **30-50**: HOLD or weak signals
- **0-30**: SELL or avoid

### Trading Horizons
- **Swing Trade (1 Week)**: ⭐ Preferred - Best for 1-week positions
- **Day Trade**: High volatility intraday opportunities
- **Short Term**: 1-month holds
- **Long Term**: 3+ month investments

### Risk Levels
- **LOW**: Stable, lower volatility
- **MEDIUM**: Balanced risk-reward
- **HIGH**: Volatile, higher potential but riskier

## Tips for Best Results

1. **Run analysis before market opens** (before 9:15 AM IST)
2. **Check daily** for fresh recommendations
3. **Always use stop loss** - Never skip this!
4. **Start small** - Test with small positions first
5. **Diversify** - Don't put all capital in one stock

## Troubleshooting

**App won't start?**
```bash
python test_setup.py
```

**No stocks showing?**
- Check internet connection
- Adjust filters in sidebar (increase max price, decrease min return)

**Analysis too slow?**
- First run takes 10-15 minutes (normal)
- Subsequent runs use 15-minute cache
- Run overnight for morning results

## Command Line Usage

Run analysis without the web interface:

```bash
python run_analysis.py
```

Results will be saved to a CSV file.

## Need Help?

Check the full README.md for:
- Detailed feature explanations
- Configuration options
- Advanced usage
- API setup instructions

---

**Ready to find your next winning stock? Let's go! 📈**
