"""
Standalone script to run stock analysis
Can be run from command line or scheduled as a cron job
"""
import sys
from datetime import datetime
from stock_analyzer import StockAnalyzer


def main():
    print("=" * 70)
    print("INDIAN STOCK ANALYZER - Standalone Analysis")
    print("=" * 70)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    try:
        # Initialize analyzer
        analyzer = StockAnalyzer()
        
        # Run analysis
        print("Starting stock analysis...")
        results = analyzer.scan_and_analyze_all_stocks()
        
        if results is not None and not results.empty:
            print("\n" + "=" * 70)
            print("ANALYSIS COMPLETE - TOP RECOMMENDATIONS")
            print("=" * 70)
            
            # Display results
            for idx, row in results.iterrows():
                print(f"\n{idx + 1}. {row['company_name']} ({row['symbol']})")
                print(f"   Price: ₹{row['current_price']:.2f}")
                print(f"   Score: {row['total_score']:.1f}/100")
                print(f"   Recommendation: {row['recommendation']}")
                print(f"   Expected Return: {row['expected_return']:.2f}%")
                print(f"   Risk: {row['risk_score']:.1f}/100")
                print(f"   Trading: {row['trading_horizon']}")
                print(f"   Targets: T1=₹{row['target_1']:.2f}, T2=₹{row['target_2']:.2f}, T3=₹{row['target_3']:.2f}")
                print(f"   Stop Loss: ₹{row['stop_loss']:.2f}")
            
            print("\n" + "=" * 70)
            print(f"Total stocks analyzed: {len(results)}")
            print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("=" * 70)
            
            # Save to CSV
            output_file = f"stock_recommendations_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            results.to_csv(output_file, index=False)
            print(f"\nResults saved to: {output_file}")
            
        else:
            print("\nNo stocks found matching the criteria.")
            print("Try adjusting the filters in config.py")
        
        return 0
        
    except Exception as e:
        print(f"\nERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
