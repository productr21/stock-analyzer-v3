"""
Test script to verify installation and setup
Run this before using the main application
"""
import sys


def test_imports():
    """Test if all required packages are installed"""
    print("Testing package imports...")
    
    packages = [
        ('streamlit', 'Streamlit'),
        ('yfinance', 'yfinance'),
        ('pandas', 'Pandas'),
        ('numpy', 'NumPy'),
        ('plotly', 'Plotly'),
        ('ta', 'TA (Technical Analysis)'),
        ('textblob', 'TextBlob'),
        ('vaderSentiment', 'VADER Sentiment'),
        ('bs4', 'BeautifulSoup4'),
        ('requests', 'Requests'),
        ('sklearn', 'scikit-learn'),
        ('dotenv', 'python-dotenv')
    ]
    
    failed = []
    
    for package, name in packages:
        try:
            __import__(package)
            print(f"  ✓ {name}")
        except ImportError:
            print(f"  ✗ {name} - NOT INSTALLED")
            failed.append(package)
    
    if failed:
        print(f"\n❌ Missing packages: {', '.join(failed)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All packages installed successfully!")
        return True


def test_talib():
    """Test TA-Lib specifically (often causes issues)"""
    print("\nTesting TA-Lib...")
    try:
        import talib
        print("  ✓ TA-Lib installed")
        return True
    except ImportError:
        print("  ⚠️  TA-Lib not installed (optional)")
        print("     The app will work without it, but some indicators may be limited")
        print("     Install instructions: https://github.com/mrjbq7/ta-lib")
        return True  # Not critical


def test_modules():
    """Test if custom modules can be imported"""
    print("\nTesting custom modules...")
    
    modules = [
        'config',
        'database',
        'stock_analyzer',
        'utils.stock_data',
        'utils.technical_analysis',
        'utils.sentiment_analysis',
        'utils.news_scraper',
        'utils.fundamental_analysis'
    ]
    
    failed = []
    
    for module in modules:
        try:
            __import__(module)
            print(f"  ✓ {module}")
        except Exception as e:
            print(f"  ✗ {module} - ERROR: {str(e)}")
            failed.append(module)
    
    if failed:
        print(f"\n❌ Failed to import: {', '.join(failed)}")
        return False
    else:
        print("\n✅ All custom modules loaded successfully!")
        return True


def test_database():
    """Test database initialization"""
    print("\nTesting database...")
    try:
        from database import StockDatabase
        db = StockDatabase()
        print("  ✓ Database initialized")
        return True
    except Exception as e:
        print(f"  ✗ Database error: {str(e)}")
        return False


def test_config():
    """Test configuration"""
    print("\nTesting configuration...")
    try:
        import config
        print(f"  ✓ Max stock price: ₹{config.MAX_STOCK_PRICE}")
        print(f"  ✓ Min return threshold: {config.MIN_RETURN_THRESHOLD}%")
        print(f"  ✓ Top recommendations: {config.TOP_RECOMMENDATIONS}")
        return True
    except Exception as e:
        print(f"  ✗ Config error: {str(e)}")
        return False


def test_stock_data():
    """Test stock data fetching"""
    print("\nTesting stock data fetching...")
    try:
        from utils.stock_data import StockDataFetcher
        fetcher = StockDataFetcher()
        
        # Test with a known stock
        test_symbol = "TATASTEEL.NS"
        print(f"  Testing with {test_symbol}...")
        
        info = fetcher.get_stock_info(test_symbol)
        if info and info['current_price'] > 0:
            print(f"  ✓ Successfully fetched {test_symbol}")
            print(f"    Price: ₹{info['current_price']:.2f}")
            return True
        else:
            print(f"  ⚠️  Could not fetch {test_symbol} - Check internet connection")
            return True  # Not critical for setup test
    except Exception as e:
        print(f"  ✗ Stock data error: {str(e)}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("INDIAN STOCK ANALYZER - Setup Test")
    print("=" * 60)
    print()
    
    tests = [
        ("Package Imports", test_imports),
        ("TA-Lib", test_talib),
        ("Custom Modules", test_modules),
        ("Database", test_database),
        ("Configuration", test_config),
        ("Stock Data", test_stock_data)
    ]
    
    results = []
    
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ {name} test failed with exception: {str(e)}")
            results.append((name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\nPassed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed! You're ready to use the application.")
        print("\nRun the application with:")
        print("  streamlit run app.py")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
