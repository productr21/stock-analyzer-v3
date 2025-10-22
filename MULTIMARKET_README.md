## 🌍 Multi-Market Stock Analyzer

An advanced AI-powered stock analysis application supporting **4 major markets**: India 🇮🇳, United States 🇺🇸, Hong Kong 🇭🇰, and China 🇨🇳.

Each market uses **analyst-specific strategies** tailored to what professional traders focus on in that region.

---

## 🎯 Market-Specific Analysis

### 🇮🇳 **India Market**
**Focus Areas:**
- Multi-timeframe technical analysis (15min, hourly, daily)
- Twitter & news sentiment analysis
- Fundamental ratios (PE, PB, ROE, Debt/Equity)
- Volume and momentum indicators
- Stocks under ₹500

### 🇺🇸 **US Market**
**Focus Areas:**
- **SEC Filings** (10-K, 10-Q, 8-K) - Regulatory compliance
- **Insider Trading Activity** - Director/officer buying/selling
- **Earnings Reports** - Quarterly results and guidance
- **Analyst Ratings** - Wall Street recommendations
- **Institutional Holdings** - Smart money tracking
- **M&A Activity** - Merger and acquisition news
- **FDA Approvals** (Healthcare sector)
- Stocks under $50

### 🇭🇰 **Hong Kong Market**
**Focus Areas:**
- **HKEX Regulatory Filings** - Exchange disclosures
- **Mainland China Policy Impact** - Beijing regulations
- **Stock Connect Flow** - Northbound/Southbound trading
- **Property Market Trends** - Real estate exposure
- **Banking Sector Health** - Financial stability
- **Cross-border M&A** - International deals
- Stocks under HK$50

### 🇨🇳 **China Market**
**Focus Areas:**
- **Government Policy** - 5-year plans, strategic sectors
- **CSRC Announcements** - Securities regulator news
- **State-Owned Enterprise (SOE) Status** - Government backing
- **Belt & Road Initiatives** - Infrastructure projects
- **Technology Crackdowns** - Regulatory risks
- **Real Estate Sector** - Property market health
- **Export/Import Data** - Trade indicators
- **Party Congress Decisions** - Political direction
- Stocks under ¥50

---

## 🚀 Quick Start

### Run Multi-Market Dashboard

```bash
streamlit run app_multimarket.py
```

The app will open at `http://localhost:8501`

### Features

1. **Market Tabs** - Switch between India, US, Hong Kong, and China
2. **Market-Specific Analysis** - Each market uses relevant factors
3. **Top 10 Recommendations** - Per market
4. **BUY/HOLD/SELL Signals** - Clear actionable recommendations
5. **Risk Scoring** - Market-adjusted risk assessment
6. **Target Prices** - Three upside targets + stop loss
7. **Market Insights** - Specific signals for each region

---

## 📊 How It Works

### India Market
```
Technical (30%) + Sentiment (20%) + News (15%) + 
Fundamental (20%) + Volume (10%) + Momentum (5%)
```

### US Market
```
Technical (20%) + SEC Filings (25%) + Insider Trading (15%) + 
Earnings (15%) + Analyst Ratings (10%) + Institutional (10%) + M&A (5%)
```

### Hong Kong Market
```
Technical (25%) + Regulatory (20%) + Mainland Policy (20%) + 
Connect Flow (15%) + Fundamental (15%) + Sentiment (5%)
```

### China Market
```
Technical (20%) + Government Policy (30%) + CSRC Regulatory (20%) + 
Fundamental (15%) + Sector Trends (10%) + Sentiment (5%)
```

---

## 🎓 What Analysts Look For

### US Market Analysts Focus On:
1. **SEC Form 4** - Insider buying (bullish signal)
2. **10-Q Filings** - Quarterly financial health
3. **8-K Filings** - Material events (acquisitions, CEO changes)
4. **Earnings Surprises** - Beat/miss vs estimates
5. **Analyst Upgrades** - Price target increases
6. **Institutional Accumulation** - Big money buying
7. **M&A Rumors** - Takeover targets

### Hong Kong Analysts Focus On:
1. **Connect Scheme Inflows** - Mainland buying HK stocks
2. **Property Exposure** - Real estate market risk
3. **Mainland Policy Changes** - Beijing regulations
4. **Currency Movements** - HKD/CNY/USD
5. **Banking Sector** - Financial system health
6. **Regulatory Announcements** - SFC/HKEX news

### China Analysts Focus On:
1. **Government Work Reports** - Policy direction
2. **NDRC Approvals** - Project greenlight
3. **SOE Reforms** - State enterprise changes
4. **Sector Crackdowns** - Regulatory risks
5. **Belt & Road Projects** - Infrastructure spending
6. **Party Congress** - Leadership changes
7. **Export Data** - Trade health

---

## 📈 Example Output

### US Stock Example
```
AAPL - Apple Inc.
Price: $175.50
Score: 82.5/100
Recommendation: BUY

Market-Specific Insights:
✓ Strong Buy from analysts
✓ High institutional ownership: 61.2%
✓ Strong earnings growth: 15.3%
✓ Insider buying detected
🎯 Analyst target: 12.5% upside
```

### China Stock Example
```
600519.SS - Kweichow Moutai
Price: ¥1,850
Score: 78.3/100
Recommendation: BUY

Market-Specific Insights:
✓ Government-favored sector: Consumer Staples
🏛 State-owned enterprise
🌱 Aligned with consumption upgrade policy
✓ Active A-share listing
```

---

## 🔧 Configuration

Edit `market_config.py` to customize:
- Price thresholds per market
- Scoring weights
- Stock lists
- Focus areas

---

## 📝 Usage Tips

### For Each Market:

**India** - Best for swing trading (1 week holds)
**US** - Watch earnings calendar and SEC filings
**Hong Kong** - Monitor mainland policy news daily
**China** - Follow government announcements closely

### Analysis Timing:

- **India**: Before 9:15 AM IST
- **US**: Before 9:30 AM EST
- **Hong Kong**: Before 9:30 AM HKT
- **China**: Before 9:30 AM CST

---

## ⚠️ Important Notes

### Data Sources:
- **US**: Yahoo Finance, SEC EDGAR (planned)
- **Hong Kong**: Yahoo Finance, HKEX (planned)
- **China**: Yahoo Finance, SSE/SZSE (planned)
- **India**: Yahoo Finance, NSE/BSE

### Limitations:
1. Some market-specific data requires API keys
2. Real-time SEC/CSRC filings need additional setup
3. Insider trading data is limited without premium sources
4. China A-shares may have data delays

### Best Practices:
1. **Diversify across markets** - Don't put all capital in one region
2. **Understand local regulations** - Each market has unique rules
3. **Watch currency risk** - Exchange rate fluctuations matter
4. **Time zone awareness** - Markets trade at different hours
5. **Political risk** - Especially for HK and China

---

## 🚀 Future Enhancements

### Planned Features:
- [ ] Real SEC EDGAR API integration
- [ ] OpenInsider data scraping
- [ ] HKEX Connect flow real-time data
- [ ] CSRC announcement auto-translation
- [ ] Multi-currency portfolio tracking
- [ ] Cross-market correlation analysis
- [ ] ADR/H-share arbitrage detection
- [ ] Earnings calendar integration

---

## 📞 Support

For issues or questions:
1. Check the main README.md
2. Review market_config.py settings
3. Verify API keys in .env file
4. Check internet connectivity

---

## 🎉 Ready to Trade Globally!

**Start analyzing stocks across 4 major markets with professional-grade insights!**

```bash
streamlit run app_multimarket.py
```

**Happy Global Investing! 🌍📈💰**
