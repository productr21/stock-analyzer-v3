# 👔 Insider Trading Analysis Guide

## 🎉 New Feature: Insider Analyst Score

The system now includes comprehensive insider trading analysis that tracks Form 4 filings and generates an **Insider Score (0-100)** to help identify bullish or bearish insider sentiment.

---

## 📊 What is Insider Analysis?

Insider trading analysis tracks when company executives, directors, and major shareholders buy or sell their own company's stock. This provides valuable signals about insider confidence in the company's future.

### Key Concept:
- **Insider Buying** = Bullish signal (they believe stock will go up)
- **Insider Selling** = Potentially bearish (but often neutral due to diversification)

---

## 🔍 Data Sources

### Primary Source (Legal Requirement):
- **SEC EDGAR** - Forms 3, 4, 5
  - Form 4 = Key filing (reports purchases/sales within 2 business days)
  - Legally required and authoritative

### Convenient Aggregators (Used by System):
- **Yahoo Finance** - Insider Transactions tab
- **OpenInsider** - Classic free tracker
- **MarketBeat** - Easy summaries
- **Seeking Alpha / Benzinga** - Friendly timelines

### What System Tracks:
- Transaction type (Purchase, Sale, Exercise, Award, etc.)
- Transaction date and reported date
- Number of shares and price
- Insider role (CEO, CFO, Director, etc.)
- Transaction value
- Ownership after transaction

---

## 🎯 Insider Score Calculation (0-100)

### Score Breakdown:

**Base Score: 50 (Neutral)**

**Positive Factors (Increase Score):**
- ✅ Open-market purchases by executives
- ✅ Large transactions ($100k+)
- ✅ Purchases by CEO/CFO/President
- ✅ Multiple insiders buying
- ✅ Repeated purchases over time
- ✅ Buying during stock weakness

**Negative Factors (Decrease Score):**
- ⚠️ Open-market sales by executives
- ⚠️ Large sales ($500k+)
- ⚠️ Multiple insiders selling
- ⚠️ Heavy selling activity

**Neutral Factors (No Impact):**
- Option exercises (compensation mechanics)
- Stock awards/grants (planned compensation)
- 10b5-1 planned sales (pre-scheduled)
- Tax-related transactions

### Weighting by Role:

| Role | Weight | Importance |
|------|--------|------------|
| **CEO** | 3.0x | Highest - knows company best |
| **CFO** | 2.5x | Very High - knows financials |
| **President** | 2.5x | Very High - strategic view |
| **10% Owner** | 2.5x | Very High - major stakeholder |
| **COO** | 2.0x | High - operational insight |
| **Director** | 1.5x | Medium-High - board level |
| **VP** | 1.2x | Medium - departmental view |
| **Officer** | 1.0x | Medium - general executive |
| **Other** | 0.8x | Lower - less strategic |

### Score Interpretation:

| Score Range | Sentiment | Meaning |
|-------------|-----------|---------|
| **70-100** | STRONG BUY | Heavy insider buying, very bullish |
| **60-69** | BUY | Moderate insider buying, bullish |
| **45-59** | NEUTRAL | Balanced or no significant activity |
| **30-44** | SELL | Moderate insider selling, bearish |
| **0-29** | STRONG SELL | Heavy insider selling, very bearish |

---

## 📈 Bullish Signals Detected

The system automatically identifies these bullish patterns:

### 1. **Key Insider Purchases**
```
✅ CEO purchased $500,000 worth of shares
✅ CFO purchased $250,000 worth of shares
```

### 2. **Multiple Purchases**
```
✅ Multiple purchases (5) show conviction
```

### 3. **Only Buying Activity**
```
✅ Only buying activity, no sales
```

### 4. **Multiple Key Insiders**
```
✅ Multiple key insiders buying (3)
```

### 5. **Purchase Value Exceeds Sales**
```
✅ Purchase value significantly exceeds sales
```

---

## ⚠️ Bearish Signals Detected

The system also identifies these bearish patterns:

### 1. **Key Insider Sales**
```
⚠️ CEO sold $2,000,000 worth of shares (may be planned)
⚠️ CFO sold $1,000,000 worth of shares (may be planned)
```

### 2. **Heavy Selling**
```
⚠️ Heavy selling activity
```

**Note:** Sales are weighted 50% less than purchases because:
- Insiders sell for diversification
- Tax obligations
- Pre-planned 10b5-1 programs
- Personal financial needs

---

## 🎯 How System Uses Insider Score

### Integration with Total Score:

**New Weighted Formula:**
```
Total Score = (Technical Score × 50%) + 
              (Pattern Score × 30%) + 
              (Insider Score × 20%)
```

**Before (V2):**
- Technical: 60%
- Pattern: 40%

**Now (V3 with Insider):**
- Technical: 50%
- Pattern: 30%
- Insider: 20%

### Impact on Recommendations:

**Example 1: Strong Insider Buying**
```
Technical Score: 65/100
Pattern Score: 70/100
Insider Score: 85/100 (Strong insider buying)

Total = (65 × 0.5) + (70 × 0.3) + (85 × 0.2)
Total = 32.5 + 21 + 17 = 70.5

Recommendation: BUY ✅
```

**Example 2: Insider Selling**
```
Technical Score: 75/100
Pattern Score: 70/100
Insider Score: 30/100 (Heavy insider selling)

Total = (75 × 0.5) + (70 × 0.3) + (30 × 0.2)
Total = 37.5 + 21 + 6 = 64.5

Recommendation: HOLD ⚠️ (downgraded from BUY)
```

---

## 📊 UI Display

### In Results Table:

```
Symbol | Name | Price | Total | Insider | Rec | Min | Max
-------|------|-------|-------|---------|-----|-----|-----
AAPL   | Apple| 175.0 | 78.5  | 85.2    | BUY | 2%  | 15%
MSFT   | Micro| 380.0 | 72.1  | 65.0    | BUY | 2%  | 12%
GOOGL  | Alpha| 140.0 | 68.5  | 45.0    | HOLD| 2%  | 10%
```

### In Detail Panel:

```
┌────────────────────────────────────────┐
│ 👔 Insider Trading Analysis            │
├────────────────────────────────────────┤
│ Insider Score: 🟢 85.2/100             │
│ Purchases: 5                           │
│ Sales: 1                               │
│                                        │
│ Summary:                               │
│ Strong insider buying: 5 purchases vs  │
│ 1 sales. Bullish signal.               │
│                                        │
│ ✅ Bullish Insider Signals:            │
│ • CEO purchased $500,000 worth         │
│ • Multiple purchases (5) show conviction│
│ • Only buying activity, no sales       │
│                                        │
│ 📈 Key Insiders Buying:                │
│ • CEO: 10,000 shares ($500,000)        │
│   Date: 2024-10-15                     │
│ • CFO: 5,000 shares ($250,000)         │
│   Date: 2024-10-18                     │
└────────────────────────────────────────┘
```

---

## 🔧 Technical Details

### Transaction Classification:

```python
# Purchases (BULLISH)
- "Purchase", "Bought", "Buy", "Acquisition"
→ Positive score

# Sales (BEARISH)
- "Sale", "Sold", "Sell", "Disposition"
→ Negative score (weighted 50%)

# Neutral (NO IMPACT)
- "Exercise", "Option", "Conversion"
- "Award", "Grant", "Restricted Stock"
→ Zero score
```

### Score Calculation:

```python
# Base score from transaction value
base_score = min(transaction_value / 100000, 20)
# $1M transaction = 10 points
# Capped at 20 points per transaction

# Apply role weight
weighted_score = base_score × role_weight

# Apply transaction type
if purchase:
    score += weighted_score
elif sale:
    score -= weighted_score × 0.5  # Sales count 50%
else:
    score += 0  # Neutral

# Final insider score
insider_score = 50 + (total_score × 2)
insider_score = clamp(0, 100)  # Keep in 0-100 range
```

---

## 💡 How to Use Insider Analysis

### 1. **Quick Screening**
```
Filter by Insider Score:
- Score >= 70: Strong insider buying
- Score >= 60: Moderate buying
- Score <= 40: Insider selling
```

### 2. **Confirmation Signal**
```
Use insider score to confirm technical signals:

Technical: BUY + Insider: 85 = Strong BUY ✅
Technical: BUY + Insider: 30 = Cautious ⚠️
Technical: SELL + Insider: 80 = Conflicting 🤔
```

### 3. **Pattern Recognition**
```
Look for these patterns:
✅ Multiple key insiders buying
✅ CEO buying during weakness
✅ Repeated purchases over time
⚠️ Heavy selling by multiple insiders
```

### 4. **Context Matters**
```
Always check:
- Are sales planned (10b5-1)?
- Are they option exercises?
- Is it diversification?
- What's the timing (before/after news)?
```

---

## 📚 Examples

### Example 1: Strong Bullish Signal

**Stock: TECH1**
```
Insider Score: 88/100 (STRONG BUY)

Activity (12 months):
- Purchases: 8
- Sales: 0
- Net Value: +$2,500,000

Bullish Signals:
✅ CEO purchased $1,000,000 worth of shares
✅ CFO purchased $500,000 worth of shares
✅ Multiple purchases (8) show conviction
✅ Only buying activity, no sales
✅ Multiple key insiders buying (3)

Key Insiders Buying:
• CEO: 20,000 shares ($1,000,000) - Oct 15
• CFO: 10,000 shares ($500,000) - Oct 18
• President: 15,000 shares ($750,000) - Oct 22

Interpretation: Very bullish! Multiple executives 
buying large amounts with their own money.
```

### Example 2: Neutral Activity

**Stock: TECH2**
```
Insider Score: 52/100 (NEUTRAL)

Activity (12 months):
- Purchases: 2
- Sales: 2
- Net Value: +$50,000

Summary: Neutral insider activity: 2 purchases 
vs 2 sales.

Interpretation: No clear signal. Balanced activity.
```

### Example 3: Bearish Signal

**Stock: TECH3**
```
Insider Score: 28/100 (STRONG SELL)

Activity (12 months):
- Purchases: 0
- Sales: 12
- Net Value: -$5,000,000

Bearish Signals:
⚠️ CEO sold $2,000,000 worth (may be planned)
⚠️ CFO sold $1,500,000 worth (may be planned)
⚠️ Heavy selling activity

Key Insiders Selling:
• CEO: 40,000 shares ($2,000,000) - Oct 10
• CFO: 30,000 shares ($1,500,000) - Oct 12
• VP: 20,000 shares ($1,000,000) - Oct 15

Interpretation: Heavy insider selling. Could be 
planned sales, but worth investigating.
```

---

## ⚠️ Important Limitations

### 1. **Reporting Lag**
- Form 4 filed within 2 business days
- Near real-time but not instantaneous
- Check filing dates vs transaction dates

### 2. **Context Required**
- One sale ≠ automatic bearish
- Check for 10b5-1 planned sales
- Consider diversification needs
- Look at patterns, not single events

### 3. **Data Quality**
- Aggregators may mis-classify
- Option exercises often confused
- Always verify important transactions
- Check actual Form 4 if critical

### 4. **Not Predictive**
- Insider buying ≠ guaranteed gains
- Insiders can be wrong
- Use as one signal among many
- Combine with technical analysis

---

## 🚀 Getting Started

### Launch V3 with Insider Analysis:
```bash
streamlit run app_advanced_v3.py
```

### View Insider Data:
1. Run analysis on any stock
2. Click "Show Details" for a stock
3. Scroll to "👔 Insider Trading Analysis"
4. Review score, signals, and key transactions

### Filter by Insider Activity:
1. Run analysis
2. Check "Insider Score" column in results
3. Sort by insider score (high to low)
4. Focus on stocks with score >= 70

---

## 📊 Summary

### ✅ **What's Included:**
- Insider Score (0-100)
- Transaction tracking (12 months)
- Bullish/bearish signal detection
- Key insider identification
- Role-based weighting
- Integration with total score

### ✅ **Benefits:**
- Identify insider confidence
- Confirm technical signals
- Spot early opportunities
- Avoid stocks with heavy selling
- Better informed decisions

### ✅ **Data Sources:**
- Yahoo Finance (primary)
- SEC EDGAR (authoritative)
- Real-time updates
- 12-month lookback

**Start using insider analysis today!**

```bash
streamlit run app_advanced_v3.py
```

**Happy Trading! 📈💰**
