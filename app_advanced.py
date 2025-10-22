"""
Streamlit UI for Advanced Stock Analyzer
Interactive dashboard with candlestick patterns, technical analysis, and return prediction
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import yfinance as yf
from advanced_stock_analyzer import AdvancedStockAnalyzer

# Page configuration
st.set_page_config(
    page_title="Advanced Stock Analyzer",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .buy-signal {
        color: #00ff00;
        font-weight: bold;
        font-size: 1.5rem;
    }
    .sell-signal {
        color: #ff0000;
        font-weight: bold;
        font-size: 1.5rem;
    }
    .hold-signal {
        color: #ffa500;
        font-weight: bold;
        font-size: 1.5rem;
    }
    .pattern-bullish {
        color: #00ff00;
        font-weight: bold;
    }
    .pattern-bearish {
        color: #ff0000;
        font-weight: bold;
    }
    .pattern-neutral {
        color: #808080;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analyzer' not in st.session_state:
    st.session_state.analyzer = AdvancedStockAnalyzer()
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'market_results' not in st.session_state:
    st.session_state.market_results = None

# Import stock universe
try:
    from stock_universe import STOCK_LISTS, get_stock_count, add_custom_stocks
    STOCK_LISTS_AVAILABLE = True
except ImportError:
    # Fallback to basic lists if stock_universe not available
    STOCK_LISTS = {
        'India - Nifty 50 (20 stocks)': [
            'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'HINDUNILVR.NS',
            'ICICIBANK.NS', 'BHARTIARTL.NS', 'SBIN.NS', 'BAJFINANCE.NS', 'ITC.NS',
            'LT.NS', 'KOTAKBANK.NS', 'AXISBANK.NS', 'ASIANPAINT.NS', 'MARUTI.NS',
            'SUNPHARMA.NS', 'TITAN.NS', 'WIPRO.NS', 'HCLTECH.NS', 'ULTRACEMCO.NS'
        ],
        'India - Midcap (10 stocks)': [
            'TATASTEEL.NS', 'SAIL.NS', 'COALINDIA.NS', 'BANKBARODA.NS', 'NTPC.NS',
            'IRFC.NS', 'RECLTD.NS', 'ASHOKLEY.NS', 'TATAPOWER.NS', 'FEDERALBNK.NS'
        ],
        'US - Tech (13 stocks)': [
            'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA',
            'NFLX', 'INTC', 'AMD', 'CRM', 'ADBE', 'CSCO'
        ]
    }
    STOCK_LISTS_AVAILABLE = False
    
    def get_stock_count(market_name):
        return len(STOCK_LISTS.get(market_name, []))
    
    def add_custom_stocks(base_list, custom_tickers):
        if isinstance(custom_tickers, str):
            custom_tickers = [t.strip() for t in custom_tickers.split(',') if t.strip()]
        return list(set(base_list + custom_tickers))


def display_candlestick_chart(ticker, period='3mo'):
    """Display candlestick chart with patterns"""
    try:
        stock = yf.Ticker(ticker)
        df = stock.history(period=period)
        
        if df.empty:
            st.warning("No data available for chart")
            return
        
        fig = go.Figure(data=[go.Candlestick(
            x=df.index,
            open=df['Open'],
            high=df['High'],
            low=df['Low'],
            close=df['Close'],
            name='Price'
        )])
        
        # Add moving averages
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        
        fig.add_trace(go.Scatter(
            x=df.index, y=df['SMA_20'],
            mode='lines', name='SMA 20',
            line=dict(color='orange', width=1)
        ))
        
        fig.add_trace(go.Scatter(
            x=df.index, y=df['SMA_50'],
            mode='lines', name='SMA 50',
            line=dict(color='blue', width=1)
        ))
        
        fig.update_layout(
            title=f'{ticker} - Candlestick Chart',
            yaxis_title='Price',
            xaxis_title='Date',
            height=500,
            template='plotly_white'
        )
        
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Error displaying chart: {str(e)}")


def display_single_stock_analysis(result):
    """Display detailed analysis for a single stock"""
    if not result:
        st.error("No analysis results available")
        return
    
    # Header
    st.markdown(f"<h1 style='text-align: center;'>{result['name']}</h1>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='text-align: center;'>{result['symbol']}</h3>", unsafe_allow_html=True)
    
    # Main metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Current Price", f"₹{result['price']:.2f}" if '.NS' in result['symbol'] else f"${result['price']:.2f}")
    
    with col2:
        score_color = "🟢" if result['total_score'] >= 70 else "🟡" if result['total_score'] >= 50 else "🔴"
        st.metric("Total Score", f"{result['total_score']:.1f}/100 {score_color}")
    
    with col3:
        rec = result['recommendation']
        rec_class = 'buy-signal' if rec == 'BUY' else 'sell-signal' if rec == 'SELL' else 'hold-signal'
        st.markdown(f"<div class='{rec_class}'>{rec}</div>", unsafe_allow_html=True)
    
    with col4:
        risk_emoji = "🟢" if result['risk_score'] < 40 else "🟡" if result['risk_score'] < 60 else "🔴"
        st.metric("Risk Score", f"{result['risk_score']:.1f}/100 {risk_emoji}")
    
    st.markdown("---")
    
    # Score breakdown
    st.subheader("📊 Score Breakdown")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Technical Score", f"{result['technical_score']:.1f}/100")
    with col2:
        st.metric("Pattern Score", f"{result['pattern_score']:.1f}/100")
    with col3:
        st.metric("Expected Return", f"{result['expected_return_min']:.1f}% - {result['expected_return_max']:.1f}%")
    
    st.markdown("---")
    
    # Targets and Stop Loss
    st.subheader("🎯 Price Targets & Stop Loss")
    col1, col2, col3, col4 = st.columns(4)
    
    currency = "₹" if '.NS' in result['symbol'] else "$"
    
    with col1:
        gain_t1 = ((result['target_1'] / result['price'] - 1) * 100)
        st.metric("Target 1 (2%)", f"{currency}{result['target_1']:.2f}", f"+{gain_t1:.2f}%")
    
    with col2:
        gain_t2 = ((result['target_2'] / result['price'] - 1) * 100)
        st.metric("Target 2 (5%)", f"{currency}{result['target_2']:.2f}", f"+{gain_t2:.2f}%")
    
    with col3:
        gain_t3 = ((result['target_3'] / result['price'] - 1) * 100)
        st.metric("Target 3 (10%)", f"{currency}{result['target_3']:.2f}", f"+{gain_t3:.2f}%")
    
    with col4:
        loss_sl = ((result['stop_loss'] / result['price'] - 1) * 100)
        st.metric("Stop Loss", f"{currency}{result['stop_loss']:.2f}", f"{loss_sl:.2f}%", delta_color="inverse")
    
    st.markdown("---")
    
    # Candlestick Pattern Analysis
    st.subheader("🕯️ Candlestick Pattern Analysis")
    patterns = result['candlestick_patterns']
    
    col1, col2 = st.columns(2)
    
    with col1:
        trend = patterns['trend']
        trend_class = 'pattern-bullish' if trend == 'BULLISH' else 'pattern-bearish' if trend == 'BEARISH' else 'pattern-neutral'
        st.markdown(f"**Trend:** <span class='{trend_class}'>{trend}</span>", unsafe_allow_html=True)
        st.metric("Pattern Strength", f"{patterns['pattern_strength']:.1f}/100")
    
    with col2:
        if patterns['bullish_patterns']:
            st.success(f"**Bullish Patterns:** {', '.join(patterns['bullish_patterns'])}")
        if patterns['bearish_patterns']:
            st.error(f"**Bearish Patterns:** {', '.join(patterns['bearish_patterns'])}")
        if patterns['neutral_patterns']:
            st.info(f"**Neutral Patterns:** {', '.join(patterns['neutral_patterns'])}")
    
    st.markdown("---")
    
    # Key Signals
    st.subheader("🔔 Key Signals")
    signals_col1, signals_col2 = st.columns(2)
    
    mid_point = len(result['signals']) // 2
    
    with signals_col1:
        for signal in result['signals'][:mid_point]:
            if signal:
                st.write(f"• {signal}")
    
    with signals_col2:
        for signal in result['signals'][mid_point:]:
            if signal:
                st.write(f"• {signal}")
    
    st.markdown("---")
    
    # Candlestick Chart
    st.subheader("📈 Candlestick Chart")
    display_candlestick_chart(result['symbol'], period='3mo')


def display_market_screening_results(results_df):
    """Display market screening results in a table"""
    if results_df.empty:
        st.warning("No stocks found matching the criteria. Try lowering the minimum return threshold.")
        return
    
    st.success(f"Found {len(results_df)} stocks matching your criteria!")
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Average Score", f"{results_df['total_score'].mean():.1f}/100")
    with col2:
        st.metric("Avg Min Return", f"{results_df['expected_return_min'].mean():.2f}%")
    with col3:
        st.metric("Avg Max Return", f"{results_df['expected_return_max'].mean():.2f}%")
    with col4:
        buy_count = len(results_df[results_df['recommendation'] == 'BUY'])
        st.metric("BUY Signals", buy_count)
    
    st.markdown("---")
    
    # Results table
    st.subheader("📋 Stock Recommendations")
    
    # Prepare display dataframe
    display_df = results_df[[
        'symbol', 'name', 'price', 'total_score', 'recommendation',
        'expected_return_min', 'expected_return_max', 'risk_score'
    ]].copy()
    
    display_df.columns = [
        'Symbol', 'Name', 'Price', 'Score', 'Recommendation',
        'Min Return %', 'Max Return %', 'Risk'
    ]
    
    # Format numbers
    display_df['Price'] = display_df['Price'].apply(lambda x: f"{x:.2f}")
    display_df['Score'] = display_df['Score'].apply(lambda x: f"{x:.1f}")
    display_df['Min Return %'] = display_df['Min Return %'].apply(lambda x: f"{x:.2f}%")
    display_df['Max Return %'] = display_df['Max Return %'].apply(lambda x: f"{x:.2f}%")
    display_df['Risk'] = display_df['Risk'].apply(lambda x: f"{x:.1f}")
    
    st.dataframe(display_df, use_container_width=True, height=400)
    
    # Detailed view selector
    st.markdown("---")
    st.subheader("🔍 View Detailed Analysis")
    
    selected_stock = st.selectbox(
        "Select a stock for detailed analysis:",
        options=results_df['symbol'].tolist(),
        format_func=lambda x: f"{x} - {results_df[results_df['symbol']==x]['name'].values[0]}"
    )
    
    if st.button("Show Detailed Analysis", type="primary"):
        selected_result = results_df[results_df['symbol'] == selected_stock].iloc[0].to_dict()
        st.markdown("---")
        display_single_stock_analysis(selected_result)
    
    # Export option
    st.markdown("---")
    csv = results_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv,
        file_name=f"stock_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )


def main():
    """Main application"""
    
    # Header
    st.markdown("<div class='main-header'>📈 Advanced Stock Analyzer</div>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Candlestick Patterns • Technical Analysis • Return Prediction</p>", unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("⚙️ Analysis Settings")
    
    # Analysis mode
    analysis_mode = st.sidebar.radio(
        "Select Analysis Mode:",
        ["Single Stock Analysis", "Market Screening"]
    )
    
    st.sidebar.markdown("---")
    
    if analysis_mode == "Single Stock Analysis":
        # Single stock analysis
        st.sidebar.subheader("📊 Single Stock")
        
        ticker = st.sidebar.text_input(
            "Enter Stock Ticker:",
            value="RELIANCE.NS",
            help="Examples: RELIANCE.NS (India), AAPL (US), 0700.HK (Hong Kong)"
        )
        
        period = st.sidebar.selectbox(
            "Analysis Period:",
            ["1mo", "3mo", "6mo", "1y"],
            index=1,
            help="Period for candlestick pattern analysis"
        )
        
        if st.sidebar.button("🔍 Analyze Stock", type="primary"):
            with st.spinner(f"Analyzing {ticker}..."):
                result = st.session_state.analyzer.analyze_stock(ticker, period=period)
                st.session_state.analysis_results = result
        
        # Display results
        if st.session_state.analysis_results:
            display_single_stock_analysis(st.session_state.analysis_results)
        else:
            st.info("👈 Enter a stock ticker and click 'Analyze Stock' to begin")
    
    else:
        # Market screening
        st.sidebar.subheader("🌍 Market Screening")
        
        # Market selection
        market_option = st.sidebar.selectbox(
            "Select Market:",
            list(STOCK_LISTS.keys()) + ["Custom Only"]
        )
        
        if market_option == "Custom Only":
            custom_tickers = st.sidebar.text_area(
                "Enter tickers (comma-separated):",
                value="RELIANCE.NS, TCS.NS, INFY.NS",
                help="Enter stock tickers separated by commas"
            )
            tickers = [t.strip() for t in custom_tickers.split(',') if t.strip()]
            st.sidebar.info(f"📝 Custom list: {len(tickers)} stocks")
        else:
            tickers = STOCK_LISTS[market_option].copy()
            stock_count = get_stock_count(market_option)
            st.sidebar.success(f"✅ Selected {stock_count} stocks from {market_option}")
            
            # Option to add custom stocks to the selected market
            st.sidebar.markdown("---")
            add_custom = st.sidebar.checkbox("➕ Add custom stocks to this list")
            
            if add_custom:
                additional_tickers = st.sidebar.text_area(
                    "Additional tickers (comma-separated):",
                    value="",
                    help="Add your own stocks to the selected market list",
                    key="additional_tickers"
                )
                
                if additional_tickers.strip():
                    custom_list = [t.strip() for t in additional_tickers.split(',') if t.strip()]
                    tickers = add_custom_stocks(tickers, custom_list)
                    st.sidebar.info(f"📊 Total stocks: {len(tickers)} (including {len(custom_list)} custom)")
                    
                    # Show added stocks
                    with st.sidebar.expander("View added stocks"):
                        for ticker in custom_list:
                            st.write(f"• {ticker}")
        
        # Parameters
        limit = st.sidebar.slider(
            "Number of top stocks:",
            min_value=5,
            max_value=50,
            value=10,
            step=5
        )
        
        min_return = st.sidebar.slider(
            "Minimum expected return (%):",
            min_value=0.0,
            max_value=10.0,
            value=2.0,
            step=0.5
        )
        
        if st.sidebar.button("🚀 Screen Market", type="primary"):
            with st.spinner(f"Analyzing {len(tickers)} stocks..."):
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Show progress
                for i in range(len(tickers)):
                    progress_bar.progress((i + 1) / len(tickers))
                    status_text.text(f"Analyzing {tickers[i]}... ({i+1}/{len(tickers)})")
                
                results = st.session_state.analyzer.analyze_market(
                    tickers=tickers,
                    limit=limit,
                    min_return=min_return
                )
                
                st.session_state.market_results = results
                progress_bar.empty()
                status_text.empty()
        
        # Display results
        if st.session_state.market_results is not None:
            display_market_screening_results(st.session_state.market_results)
        else:
            st.info("👈 Configure settings and click 'Screen Market' to begin")
    
    # Footer
    st.sidebar.markdown("---")
    st.sidebar.markdown("### ℹ️ About")
    st.sidebar.info(
        """
        **Advanced Stock Analyzer**
        
        Features:
        - Candlestick pattern analysis
        - Technical indicators (RSI, MACD, MA, BB)
        - Return prediction (2%-10%)
        - Risk assessment
        - Multi-market support
        
        ⚠️ **Disclaimer:** For educational purposes only. Not financial advice.
        """
    )
    
    # Version info
    st.sidebar.markdown("---")
    st.sidebar.caption(f"Version 1.0 | {datetime.now().strftime('%Y-%m-%d')}")


if __name__ == "__main__":
    main()
