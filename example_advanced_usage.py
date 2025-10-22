"""
Example Usage of Advanced Stock Analyzer
Demonstrates various use cases and features
"""
from advanced_stock_analyzer import AdvancedStockAnalyzer
import pandas as pd


def example_1_single_stock():
    """Example 1: Analyze a single stock in detail"""
    print("\n" + "="*70)
    print("EXAMPLE 1: Single Stock Analysis")
    print("="*70)
    
    analyzer = AdvancedStockAnalyzer()
    
    # Analyze Reliance Industries
    result = analyzer.analyze_stock('RELIANCE.NS', period='3mo')
    
    if result:
        print(f"\nStock: {result['name']}")
        print(f"Symbol: {result['symbol']}")
        print(f"Current Price: ₹{result['price']:.2f}")
        print(f"\nScores:")
        print(f"  Total Score: {result['total_score']:.1f}/100")
        print(f"  Technical Score: {result['technical_score']:.1f}/100")
        print(f"  Pattern Score: {result['pattern_score']:.1f}/100")
        print(f"  Risk Score: {result['risk_score']:.1f}/100")
        print(f"\nRecommendation: {result['recommendation']}")
        print(f"Expected Return: {result['expected_return_min']:.2f}% to {result['expected_return_max']:.2f}%")
        print(f"\nCandlestick Analysis:")
        print(f"  Trend: {result['candlestick_patterns']['trend']}")
        print(f"  Strength: {result['candlestick_patterns']['pattern_strength']:.1f}/100")
        if result['candlestick_patterns']['bullish_patterns']:
            print(f"  Bullish Patterns: {', '.join(result['candlestick_patterns']['bullish_patterns'])}")
        if result['candlestick_patterns']['bearish_patterns']:
            print(f"  Bearish Patterns: {', '.join(result['candlestick_patterns']['bearish_patterns'])}")


def example_2_market_screening():
    """Example 2: Screen multiple stocks for opportunities"""
    print("\n" + "="*70)
    print("EXAMPLE 2: Market Screening")
    print("="*70)
    
    analyzer = AdvancedStockAnalyzer()
    
    # Define stock universe
    nifty_stocks = [
        'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'HINDUNILVR.NS',
        'ICICIBANK.NS', 'BHARTIARTL.NS', 'SBIN.NS', 'BAJFINANCE.NS', 'ITC.NS'
    ]
    
    print(f"\nScreening {len(nifty_stocks)} stocks...")
    print(f"Minimum return filter: 2.0%")
    
    # Analyze market
    results = analyzer.analyze_market(
        tickers=nifty_stocks,
        limit=5,
        min_return=2.0
    )
    
    if not results.empty:
        print(f"\nTop {len(results)} Opportunities:")
        print("\n{:<15} {:<10} {:<10} {:<12} {:<8}".format(
            'Symbol', 'Price', 'Score', 'Return', 'Rec'
        ))
        print("-"*70)
        
        for idx, row in results.iterrows():
            print("{:<15} ₹{:<9.2f} {:<10.1f} {:.1f}%-{:.1f}% {:<8}".format(
                row['symbol'],
                row['price'],
                row['total_score'],
                row['expected_return_min'],
                row['expected_return_max'],
                row['recommendation']
            ))


def example_3_buy_signals_only():
    """Example 3: Filter for strong BUY signals only"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Strong BUY Signals Only")
    print("="*70)
    
    analyzer = AdvancedStockAnalyzer()
    
    stocks = [
        'TATASTEEL.NS', 'SAIL.NS', 'COALINDIA.NS', 'BANKBARODA.NS',
        'NTPC.NS', 'IRFC.NS', 'RECLTD.NS', 'ASHOKLEY.NS'
    ]
    
    print(f"\nAnalyzing {len(stocks)} stocks for strong BUY signals...")
    
    results = analyzer.analyze_market(stocks, limit=20, min_return=2.0)
    
    if not results.empty:
        # Filter for strong buy signals
        strong_buys = results[
            (results['recommendation'] == 'BUY') &
            (results['total_score'] > 70) &
            (results['risk_score'] < 60)
        ]
        
        if not strong_buys.empty:
            print(f"\nFound {len(strong_buys)} strong BUY signals:")
            
            for idx, stock in strong_buys.iterrows():
                print(f"\n{stock['symbol']} - {stock['name']}")
                print(f"  Score: {stock['total_score']:.1f}/100")
                print(f"  Entry: ₹{stock['price']:.2f}")
                print(f"  Target 1: ₹{stock['target_1']:.2f} (+{((stock['target_1']/stock['price']-1)*100):.1f}%)")
                print(f"  Target 2: ₹{stock['target_2']:.2f} (+{((stock['target_2']/stock['price']-1)*100):.1f}%)")
                print(f"  Stop Loss: ₹{stock['stop_loss']:.2f} ({((stock['stop_loss']/stock['price']-1)*100):.1f}%)")
                print(f"  Risk: {stock['risk_score']:.1f}/100")
        else:
            print("\nNo strong BUY signals found with current criteria.")


def example_4_pattern_focused():
    """Example 4: Focus on candlestick patterns"""
    print("\n" + "="*70)
    print("EXAMPLE 4: Candlestick Pattern Focus")
    print("="*70)
    
    analyzer = AdvancedStockAnalyzer()
    
    stocks = ['RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS']
    
    print(f"\nAnalyzing candlestick patterns for {len(stocks)} stocks...")
    
    for ticker in stocks:
        result = analyzer.analyze_stock(ticker, period='3mo')
        
        if result:
            patterns = result['candlestick_patterns']
            print(f"\n{result['symbol']}:")
            print(f"  Trend: {patterns['trend']}")
            print(f"  Pattern Score: {result['pattern_score']:.1f}/100")
            
            if patterns['bullish_patterns']:
                print(f"  Bullish: {', '.join(patterns['bullish_patterns'])}")
            if patterns['bearish_patterns']:
                print(f"  Bearish: {', '.join(patterns['bearish_patterns'])}")
            if patterns['neutral_patterns']:
                print(f"  Neutral: {', '.join(patterns['neutral_patterns'])}")


def example_5_export_to_csv():
    """Example 5: Export results to CSV"""
    print("\n" + "="*70)
    print("EXAMPLE 5: Export Results to CSV")
    print("="*70)
    
    analyzer = AdvancedStockAnalyzer()
    
    stocks = [
        'RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS',
        'ICICIBANK.NS', 'HINDUNILVR.NS', 'BHARTIARTL.NS'
    ]
    
    print(f"\nAnalyzing {len(stocks)} stocks...")
    
    results = analyzer.analyze_market(stocks, limit=10, min_return=2.0)
    
    if not results.empty:
        # Select key columns
        export_df = results[[
            'symbol', 'name', 'price', 'total_score', 'technical_score',
            'pattern_score', 'risk_score', 'recommendation',
            'expected_return_min', 'expected_return_max',
            'target_1', 'target_2', 'target_3', 'stop_loss'
        ]]
        
        filename = 'stock_analysis_results.csv'
        export_df.to_csv(filename, index=False)
        print(f"\n✓ Results exported to {filename}")
        print(f"  Total stocks: {len(export_df)}")
        print(f"  Columns: {', '.join(export_df.columns)}")


def example_6_risk_based_filtering():
    """Example 6: Filter by risk tolerance"""
    print("\n" + "="*70)
    print("EXAMPLE 6: Risk-Based Filtering")
    print("="*70)
    
    analyzer = AdvancedStockAnalyzer()
    
    stocks = [
        'RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS',
        'ICICIBANK.NS', 'HINDUNILVR.NS', 'BHARTIARTL.NS', 'SBIN.NS'
    ]
    
    results = analyzer.analyze_market(stocks, limit=20, min_return=2.0)
    
    if not results.empty:
        print("\nLow Risk Stocks (Risk Score < 40):")
        low_risk = results[results['risk_score'] < 40]
        if not low_risk.empty:
            for idx, stock in low_risk.iterrows():
                print(f"  {stock['symbol']}: Score {stock['total_score']:.1f}, Risk {stock['risk_score']:.1f}")
        else:
            print("  None found")
        
        print("\nMedium Risk Stocks (40 <= Risk Score < 60):")
        med_risk = results[(results['risk_score'] >= 40) & (results['risk_score'] < 60)]
        if not med_risk.empty:
            for idx, stock in med_risk.iterrows():
                print(f"  {stock['symbol']}: Score {stock['total_score']:.1f}, Risk {stock['risk_score']:.1f}")
        else:
            print("  None found")
        
        print("\nHigh Risk Stocks (Risk Score >= 60):")
        high_risk = results[results['risk_score'] >= 60]
        if not high_risk.empty:
            for idx, stock in high_risk.iterrows():
                print(f"  {stock['symbol']}: Score {stock['total_score']:.1f}, Risk {stock['risk_score']:.1f}")
        else:
            print("  None found")


def main():
    """Run all examples"""
    print("\n" + "="*70)
    print("ADVANCED STOCK ANALYZER - EXAMPLE USAGE")
    print("="*70)
    
    examples = [
        ("Single Stock Analysis", example_1_single_stock),
        ("Market Screening", example_2_market_screening),
        ("Strong BUY Signals", example_3_buy_signals_only),
        ("Candlestick Patterns", example_4_pattern_focused),
        ("Export to CSV", example_5_export_to_csv),
        ("Risk-Based Filtering", example_6_risk_based_filtering)
    ]
    
    print("\nAvailable Examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"{i}. {name}")
    print("0. Run all examples")
    
    choice = input("\nSelect example (0-6) [default: 1]: ").strip() or "1"
    
    try:
        choice_num = int(choice)
        
        if choice_num == 0:
            # Run all examples
            for name, func in examples:
                func()
        elif 1 <= choice_num <= len(examples):
            # Run selected example
            examples[choice_num - 1][1]()
        else:
            print("Invalid choice. Running example 1...")
            example_1_single_stock()
    except ValueError:
        print("Invalid input. Running example 1...")
        example_1_single_stock()
    
    print("\n" + "="*70)
    print("Examples completed!")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
