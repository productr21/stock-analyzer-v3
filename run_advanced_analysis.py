"""
Runner script for Advanced Stock Analyzer
Analyzes stocks with candlestick patterns, technical indicators, and return predictions
"""
import pandas as pd
from datetime import datetime
from advanced_stock_analyzer import AdvancedStockAnalyzer


def print_header(title):
    """Print formatted header"""
    print(f"\n{'='*70}")
    print(f"{title:^70}")
    print(f"{'='*70}\n")


def print_stock_analysis(result):
    """Print detailed stock analysis"""
    print(f"\n{'-'*70}")
    print(f"  {result['symbol']} - {result['name']}")
    print(f"{'-'*70}")
    print(f"  Current Price: ₹{result['price']:.2f}")
    print(f"  Total Score: {result['total_score']:.1f}/100")
    print(f"  Technical Score: {result['technical_score']:.1f}/100")
    print(f"  Pattern Score: {result['pattern_score']:.1f}/100")
    print(f"  Risk Score: {result['risk_score']:.1f}/100")
    print(f"  Recommendation: {result['recommendation']}")
    print(f"  Expected Return: {result['expected_return_min']:.2f}% to {result['expected_return_max']:.2f}%")
    
    print(f"\n  Targets:")
    print(f"    T1: ₹{result['target_1']:.2f} (+{((result['target_1']/result['price']-1)*100):.2f}%)")
    print(f"    T2: ₹{result['target_2']:.2f} (+{((result['target_2']/result['price']-1)*100):.2f}%)")
    print(f"    T3: ₹{result['target_3']:.2f} (+{((result['target_3']/result['price']-1)*100):.2f}%)")
    print(f"  Stop Loss: ₹{result['stop_loss']:.2f} ({((result['stop_loss']/result['price']-1)*100):.2f}%)")
    
    print(f"\n  Candlestick Analysis:")
    patterns = result['candlestick_patterns']
    print(f"    Trend: {patterns['trend']}")
    print(f"    Pattern Strength: {patterns['pattern_strength']:.1f}/100")
    if patterns['bullish_patterns']:
        print(f"    Bullish Patterns: {', '.join(patterns['bullish_patterns'])}")
    if patterns['bearish_patterns']:
        print(f"    Bearish Patterns: {', '.join(patterns['bearish_patterns'])}")
    if patterns['neutral_patterns']:
        print(f"    Neutral Patterns: {', '.join(patterns['neutral_patterns'])}")
    
    print(f"\n  Key Signals:")
    for signal in result['signals'][:5]:
        if signal:
            print(f"    • {signal}")


def print_summary_table(df):
    """Print summary table of all stocks"""
    print(f"\n{'='*70}")
    print(f"{'SUMMARY TABLE':^70}")
    print(f"{'='*70}")
    
    print(f"\n{'Rank':<6} {'Symbol':<15} {'Price':<10} {'Score':<8} {'Return':<12} {'Rec':<6}")
    print(f"{'-'*70}")
    
    for idx, row in df.iterrows():
        rank = idx + 1
        symbol = row['symbol'][:14]
        price = f"₹{row['price']:.2f}"
        score = f"{row['total_score']:.1f}"
        ret = f"{row['expected_return_min']:.1f}%-{row['expected_return_max']:.1f}%"
        rec = row['recommendation']
        
        print(f"{rank:<6} {symbol:<15} {price:<10} {score:<8} {ret:<12} {rec:<6}")
    
    print(f"{'-'*70}")
    print(f"\nTotal Stocks Analyzed: {len(df)}")
    print(f"Average Score: {df['total_score'].mean():.1f}/100")
    print(f"Average Expected Return (Min): {df['expected_return_min'].mean():.2f}%")
    print(f"Average Expected Return (Max): {df['expected_return_max'].mean():.2f}%")
    print(f"Average Risk Score: {df['risk_score'].mean():.1f}/100")


def main():
    """Main execution function"""
    
    print_header("ADVANCED STOCK ANALYZER")
    print("Features: Technical Analysis, Candlestick Patterns, Return Prediction")
    print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Initialize analyzer
    analyzer = AdvancedStockAnalyzer()
    
    # Import stock universe
    try:
        from stock_universe import STOCK_LISTS, add_custom_stocks
        stock_lists = {
            'INDIA_ALL': STOCK_LISTS.get('India - All (160 stocks)', []),
            'INDIA_NIFTY50': STOCK_LISTS.get('India - Nifty 50', []),
            'INDIA_MIDCAP': STOCK_LISTS.get('India - Midcap (60 stocks)', []),
            'INDIA_SMALLCAP': STOCK_LISTS.get('India - Smallcap (50 stocks)', []),
            'US_ALL': STOCK_LISTS.get('US - All (100 stocks)', []),
            'US_TECH': STOCK_LISTS.get('US - Tech', []),
            'US_FINANCE': STOCK_LISTS.get('US - Finance', []),
        }
    except ImportError:
        # Fallback to basic lists
        stock_lists = {
            'INDIA_NIFTY50': [
                'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'HINDUNILVR.NS',
                'ICICIBANK.NS', 'BHARTIARTL.NS', 'SBIN.NS', 'BAJFINANCE.NS', 'ITC.NS',
                'LT.NS', 'KOTAKBANK.NS', 'AXISBANK.NS', 'ASIANPAINT.NS', 'MARUTI.NS',
                'SUNPHARMA.NS', 'TITAN.NS', 'WIPRO.NS', 'HCLTECH.NS', 'ULTRACEMCO.NS'
            ],
            'US_TECH': [
                'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA',
                'NFLX', 'INTC', 'AMD', 'CRM', 'ADBE', 'CSCO'
            ]
        }
        
        def add_custom_stocks(base_list, custom_tickers):
            if isinstance(custom_tickers, str):
                custom_tickers = [t.strip() for t in custom_tickers.split(',') if t.strip()]
            return list(set(base_list + custom_tickers))

    # Choose market
    print("\nAvailable Markets:")
    print("1. INDIA_ALL (160 stocks - All caps)")
    print("2. INDIA_NIFTY50 (50 stocks - Large cap)")
    print("3. INDIA_MIDCAP (60 stocks - Mid cap)")
    print("4. INDIA_SMALLCAP (50 stocks - Small cap)")
    print("5. US_ALL (100 stocks - All sectors)")
    print("6. US_TECH (Tech stocks)")
    print("7. Custom (Enter your own tickers)")
    print("8. Add to existing list (Select market + add custom)")
    
    choice = input("\nSelect market (1-8) [default: 1]: ").strip() or "1"
    
    if choice == "1":
        tickers = stock_lists.get('INDIA_ALL', stock_lists['INDIA_NIFTY50'])
        market_name = "INDIA ALL (160 stocks)"
    elif choice == "2":
        tickers = stock_lists['INDIA_NIFTY50']
        market_name = "INDIA NIFTY 50"
    elif choice == "3":
        tickers = stock_lists.get('INDIA_MIDCAP', [])
        market_name = "INDIA MIDCAP"
    elif choice == "4":
        tickers = stock_lists.get('INDIA_SMALLCAP', [])
        market_name = "INDIA SMALLCAP"
    elif choice == "5":
        tickers = stock_lists.get('US_ALL', stock_lists.get('US_TECH', []))
        market_name = "US ALL (100 stocks)"
    elif choice == "6":
        tickers = stock_lists.get('US_TECH', [])
        market_name = "US TECH"
    elif choice == "7":
        ticker_input = input("Enter comma-separated tickers (e.g., RELIANCE.NS,TCS.NS): ")
        tickers = [t.strip() for t in ticker_input.split(',') if t.strip()]
        market_name = "CUSTOM"
    elif choice == "8":
        print("\nSelect base market:")
        print("1. INDIA_ALL")
        print("2. INDIA_NIFTY50")
        print("3. US_ALL")
        base_choice = input("Base market (1-3) [default: 1]: ").strip() or "1"
        
        if base_choice == "1":
            tickers = stock_lists.get('INDIA_ALL', stock_lists['INDIA_NIFTY50']).copy()
            market_name = "INDIA ALL"
        elif base_choice == "2":
            tickers = stock_lists['INDIA_NIFTY50'].copy()
            market_name = "INDIA NIFTY 50"
        else:
            tickers = stock_lists.get('US_ALL', []).copy()
            market_name = "US ALL"
        
        additional = input("\nEnter additional tickers (comma-separated): ")
        if additional.strip():
            tickers = add_custom_stocks(tickers, additional)
            market_name += " + CUSTOM"
    else:
        tickers = stock_lists.get('INDIA_ALL', stock_lists['INDIA_NIFTY50'])
        market_name = "INDIA ALL"
    
    # Get parameters
    try:
        limit = int(input("\nNumber of top stocks to show [default: 10]: ").strip() or "10")
    except:
        limit = 10
    
    try:
        min_return = float(input("Minimum expected return % [default: 2.0]: ").strip() or "2.0")
    except:
        min_return = 2.0
    
    print_header(f"ANALYZING {market_name} MARKET")
    print(f"Stocks to analyze: {len(tickers)}")
    print(f"Minimum return filter: {min_return}%")
    print(f"Top stocks to display: {limit}")
    
    # Analyze market
    start_time = datetime.now()
    results_df = analyzer.analyze_market(tickers, limit=limit, min_return=min_return)
    end_time = datetime.now()
    
    analysis_time = (end_time - start_time).total_seconds()
    
    if results_df.empty:
        print("\n⚠️  No stocks found matching the criteria!")
        print(f"   Try lowering the minimum return threshold or analyzing different stocks.")
        return
    
    # Print results
    print_header(f"TOP {len(results_df)} STOCK RECOMMENDATIONS")
    
    # Print detailed analysis for each stock
    for idx, row in results_df.iterrows():
        print_stock_analysis(row.to_dict())
    
    # Print summary table
    print_summary_table(results_df)
    
    # Print analysis statistics
    print(f"\n{'='*70}")
    print(f"{'ANALYSIS STATISTICS':^70}")
    print(f"{'='*70}")
    print(f"\nAnalysis completed in {analysis_time:.1f} seconds")
    print(f"Stocks meeting criteria: {len(results_df)}/{len(tickers)}")
    
    # Recommendation breakdown
    buy_count = len(results_df[results_df['recommendation'] == 'BUY'])
    hold_count = len(results_df[results_df['recommendation'] == 'HOLD'])
    sell_count = len(results_df[results_df['recommendation'] == 'SELL'])
    
    print(f"\nRecommendation Breakdown:")
    print(f"  BUY:  {buy_count} stocks")
    print(f"  HOLD: {hold_count} stocks")
    print(f"  SELL: {sell_count} stocks")
    
    # Export option
    export = input("\n\nExport results to CSV? (y/n) [default: n]: ").strip().lower()
    if export == 'y':
        filename = f"stock_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        results_df.to_csv(filename, index=False)
        print(f"\n✓ Results exported to {filename}")
    
    print(f"\n{'='*70}")
    print(f"{'ANALYSIS COMPLETE':^70}")
    print(f"{'='*70}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Analysis interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
