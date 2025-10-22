# ✅ Installation & Usage Checklist

## 📦 Installation Checklist

### Prerequisites
- [ ] Python 3.8 or higher installed
- [ ] pip package manager available
- [ ] Internet connection active
- [ ] 2GB+ free disk space

### Installation Steps
- [ ] Navigate to project directory
- [ ] Run installation script:
  - **macOS/Linux**: `bash install.sh`
  - **Windows**: `install.bat`
  - **Manual**: `pip install -r requirements.txt`
- [ ] Verify installation: `python test_setup.py`
- [ ] All tests passed ✓

### Optional Setup
- [ ] Get NewsAPI key from [newsapi.org](https://newsapi.org/)
- [ ] Copy `.env.example` to `.env`
- [ ] Add API keys to `.env` file
- [ ] (Optional) Twitter API credentials
- [ ] (Optional) Alpha Vantage key

## 🚀 First Run Checklist

### Before First Analysis
- [ ] Read QUICKSTART.md
- [ ] Understand BUY/HOLD/SELL signals
- [ ] Know your risk tolerance
- [ ] Set investment budget
- [ ] Have trading account ready

### Running First Analysis
- [ ] Start application: `streamlit run app.py`
- [ ] Dashboard opens in browser
- [ ] Click "Run Fresh Analysis" in sidebar
- [ ] Wait 10-15 minutes for completion
- [ ] Review top 10 recommendations

### Understanding Results
- [ ] Check overall scores (70+ = strong)
- [ ] Review risk levels (LOW/MEDIUM/HIGH)
- [ ] Note target prices (T1, T2, T3)
- [ ] Set stop loss levels
- [ ] Understand trading horizon
- [ ] Read detailed breakdowns

## 📊 Daily Usage Checklist

### Morning Routine (Before Market Opens)
- [ ] Run fresh analysis (before 9:15 AM IST)
- [ ] Review top 10 stocks
- [ ] Check news and sentiment
- [ ] Verify fundamental scores
- [ ] Select 2-3 stocks based on risk
- [ ] Plan entry strategy

### During Market Hours
- [ ] Monitor selected stocks
- [ ] Check for entry opportunities
- [ ] Set stop loss orders
- [ ] Track target levels
- [ ] Adjust positions if needed

### End of Day
- [ ] Review performance
- [ ] Update positions
- [ ] Plan for next day
- [ ] Check news updates

## 🎯 Trading Checklist

### Before Entering a Trade
- [ ] Stock has BUY recommendation
- [ ] Score is 60+ (preferably 70+)
- [ ] Risk level acceptable for you
- [ ] Understand the trading horizon
- [ ] Know all three targets
- [ ] Stop loss level noted
- [ ] Position size calculated
- [ ] Funds available

### Entering the Trade
- [ ] Use limit orders
- [ ] Enter near support levels
- [ ] Set stop loss immediately
- [ ] Set target alerts
- [ ] Document entry price
- [ ] Note entry date/time

### Managing the Trade
- [ ] Monitor daily
- [ ] Check news updates
- [ ] Watch for target hits
- [ ] Respect stop loss
- [ ] Trail stop loss if profitable
- [ ] Book partial profits at targets

### Exiting the Trade
- [ ] Target reached OR
- [ ] Stop loss hit OR
- [ ] Recommendation changed to SELL
- [ ] Document exit price
- [ ] Calculate profit/loss
- [ ] Learn from the trade

## ⚠️ Risk Management Checklist

### Position Sizing
- [ ] Never invest more than 5-10% per stock
- [ ] Adjust size based on risk score
- [ ] Lower size for HIGH risk stocks
- [ ] Keep cash reserve (20-30%)

### Stop Loss Rules
- [ ] Always set stop loss
- [ ] Never move stop loss down
- [ ] Can trail stop loss up
- [ ] Exit if stop loss hit
- [ ] No exceptions!

### Diversification
- [ ] Maximum 5-7 stocks at once
- [ ] Different sectors
- [ ] Mix of risk levels
- [ ] Not all in one trading horizon

### Capital Protection
- [ ] Maximum 2% risk per trade
- [ ] Maximum 6% risk across all trades
- [ ] Stop trading after 3 consecutive losses
- [ ] Review strategy if losing

## 🔧 Maintenance Checklist

### Weekly
- [ ] Run fresh analysis daily
- [ ] Clear old database entries
- [ ] Update stock list if needed
- [ ] Review performance
- [ ] Adjust filters if needed

### Monthly
- [ ] Update Python packages
- [ ] Review configuration
- [ ] Analyze success rate
- [ ] Adjust scoring weights if needed
- [ ] Backup database

### As Needed
- [ ] Update API keys
- [ ] Add new stocks to list
- [ ] Modify risk parameters
- [ ] Customize indicators
- [ ] Export historical data

## 📚 Learning Checklist

### Documentation
- [ ] Read README.md completely
- [ ] Review FEATURES.md
- [ ] Understand scoring system
- [ ] Learn about indicators
- [ ] Study risk assessment

### Practice
- [ ] Start with paper trading
- [ ] Test with small amounts
- [ ] Track all trades
- [ ] Learn from mistakes
- [ ] Gradually increase size

### Continuous Improvement
- [ ] Keep trading journal
- [ ] Review weekly performance
- [ ] Identify patterns
- [ ] Adjust strategy
- [ ] Stay updated on market

## 🐛 Troubleshooting Checklist

### Installation Issues
- [ ] Python version correct?
- [ ] All packages installed?
- [ ] TA-Lib installed? (optional)
- [ ] Run `python test_setup.py`
- [ ] Check error messages

### Runtime Issues
- [ ] Internet connection working?
- [ ] API keys valid? (if used)
- [ ] Database not corrupted?
- [ ] Sufficient disk space?
- [ ] Check logs for errors

### Data Issues
- [ ] Stock symbols correct?
- [ ] Market hours? (best results)
- [ ] Yahoo Finance accessible?
- [ ] News sources reachable?
- [ ] Try different stocks

### Performance Issues
- [ ] Clear cache (restart app)
- [ ] Reduce stock list
- [ ] Increase cache duration
- [ ] Run overnight
- [ ] Check system resources

## 📈 Success Metrics Checklist

### Track These Metrics
- [ ] Win rate (% profitable trades)
- [ ] Average profit per trade
- [ ] Average loss per trade
- [ ] Profit factor (gross profit / gross loss)
- [ ] Maximum drawdown
- [ ] Sharpe ratio (if advanced)

### Monthly Review
- [ ] Total return %
- [ ] Number of trades
- [ ] Best performing stocks
- [ ] Worst performing stocks
- [ ] Lessons learned

### Quarterly Assessment
- [ ] Overall portfolio performance
- [ ] Strategy effectiveness
- [ ] Risk management success
- [ ] Areas for improvement
- [ ] Adjust approach if needed

## ⚡ Quick Reference

### Commands
```bash
# Install
pip install -r requirements.txt

# Test setup
python test_setup.py

# Run dashboard
streamlit run app.py

# Run CLI analysis
python run_analysis.py
```

### Key Files
- **app.py**: Main dashboard
- **config.py**: Settings
- **requirements.txt**: Dependencies
- **.env**: API keys (create from .env.example)

### Important Numbers
- Max price: ₹500 (configurable)
- Min return: 10% (configurable)
- Top picks: 10 stocks
- Cache: 15 minutes
- Analysis time: 10-15 minutes (first run)

### Risk Levels
- **LOW**: 0-30 (conservative)
- **MEDIUM**: 30-60 (balanced)
- **HIGH**: 60-100 (aggressive)

### Recommendations
- **BUY**: Score 60+, acceptable risk
- **HOLD**: Score 40-60, mixed signals
- **SELL**: Score <40, high risk

---

## 🎉 Ready to Start?

Once all installation items are checked:
1. ✅ Run `streamlit run app.py`
2. ✅ Click "Run Fresh Analysis"
3. ✅ Review recommendations
4. ✅ Start trading smartly!

**Good luck and happy investing! 📈💰**
