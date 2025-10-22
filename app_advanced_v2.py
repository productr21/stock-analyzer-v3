import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import yfinance as yf
from advanced_stock_analyzer import AdvancedStockAnalyzer
from wishlist_manager import WishlistManager, StockValidator
from email_notifier import EmailNotifier, get_market_status

# Page configuration
st.set_page_config(
    page_title="Advanced Stock Analyzer v2",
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
    .step-header {
        background-color: #1f77b4;
        color: white;
        padding: 10px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .stock-tag {
        display: inline-block;
        background-color: #e8f4f8;
        padding: 5px 10px;
        margin: 5px;
        border-radius: 15px;
        border: 1px solid #1f77b4;
    }
    .buy-signal {
        color: #00ff00;
        font-weight: bold;
    }
    .sell-signal {
        color: #ff0000;
        font-weight: bold;
    }
    .hold-signal {
        color: #ffa500;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analyzer' not in st.session_state:
    st.session_state.analyzer = AdvancedStockAnalyzer()
if 'wishlist_manager' not in st.session_state:
    st.session_state.wishlist_manager = WishlistManager()
if 'stock_validator' not in st.session_state:
    st.session_state.stock_validator = StockValidator()
if 'email_notifier' not in st.session_state:
    st.session_state.email_notifier = EmailNotifier()
if 'custom_stocks' not in st.session_state:
    st.session_state.custom_stocks = []
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'current_wishlist_name' not in st.session_state:
    st.session_state.current_wishlist_name = ""

# Import stock universe
try:
    from stock_universe import STOCK_LISTS, get_stock_count, add_custom_stocks
except ImportError:
    STOCK_LISTS = {
        'India - All (160 stocks)': [],
        'US - All (100 stocks)': []
    }
    def get_stock_count(market): return 0
    def add_custom_stocks(base, custom): return list(set(base + custom))

# Main header
st.markdown('<h1 class="main-header">📈 Advanced Stock Analyzer v2</h1>', unsafe_allow_html=True)
st.markdown("**Wishlist • Email Alerts • Dynamic Returns • Smart Tags**")

# Sidebar - Main Navigation
st.sidebar.title("🎯 Navigation")
mode = st.sidebar.radio(
    "Select Mode:",
    ["🔍 New Analysis", "📋 My Wishlists", "⚙️ Settings"]
)

# ============================================================================
# MODE 1: NEW ANALYSIS
# ============================================================================
if mode == "🔍 New Analysis":
    st.markdown('<div class="step-header">Step 1: Select Market</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        market_option = st.selectbox(
            "Choose Market:",
            list(STOCK_LISTS.keys()),
            help="Select a predefined market or create custom list"
        )
    
    with col2:
        stock_count = get_stock_count(market_option)
        st.metric("Stocks in Market", stock_count)
    
    # Step 2: Minimum Return
    st.markdown('<div class="step-header">Step 2: Set Minimum Expected Return</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        min_return = st.slider(
            "Minimum Return %:",
            min_value=0.0,
            max_value=20.0,
            value=2.0,
            step=0.5,
            help="Filter stocks with at least this expected return"
        )
    
    with col2:
        top_stocks = st.slider(
            "Top N Stocks:",
            min_value=5,
            max_value=50,
            value=10,
            step=5
        )
    
    with col3:
        analysis_period = st.selectbox(
            "Analysis Period:",
            ["1mo", "3mo", "6mo", "1y"],
            index=1
        )
    
    # Step 3: Add Custom Stocks with Tags
    st.markdown('<div class="step-header">Step 3: Add Your Stocks (Optional)</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        stock_input = st.text_input(
            "Enter stock name or ticker:",
            placeholder="e.g., Reliance, IRCTC.NS, Apple, AAPL",
            help="Type stock name (e.g., 'Reliance') or ticker (e.g., 'RELIANCE.NS')"
        )
    
    with col2:
        if st.button("➕ Add Stock", use_container_width=True):
            if stock_input:
                # Try to validate/suggest ticker
                validator = st.session_state.stock_validator
                
                # Check if it's already a valid ticker format
                if '.' in stock_input or stock_input.isupper():
                    is_valid, ticker, message = validator.validate_ticker(stock_input)
                    if is_valid:
                        if ticker not in st.session_state.custom_stocks:
                            st.session_state.custom_stocks.append(ticker)
                            st.success(message)
                        else:
                            st.info(f"✓ {ticker} already added")
                    else:
                        st.error(message)
                else:
                    # Try to suggest ticker from name
                    suggested_ticker = validator.suggest_ticker(stock_input)
                    if suggested_ticker:
                        is_valid, ticker, message = validator.validate_ticker(suggested_ticker)
                        if is_valid:
                            if ticker not in st.session_state.custom_stocks:
                                st.session_state.custom_stocks.append(ticker)
                                st.success(f"✅ Added: {message}")
                            else:
                                st.info(f"✓ {ticker} already added")
                        else:
                            st.error(f"Could not validate suggested ticker: {suggested_ticker}")
                    else:
                        # Show search results
                        search_results = validator.search_stock(stock_input)
                        if search_results:
                            st.warning(f"❓ Did you mean one of these?")
                            for name, ticker in search_results[:5]:
                                st.write(f"• {name} ({ticker})")
                        else:
                            st.error(f"❌ Could not find stock: {stock_input}")
    
    # Display added stocks as tags
    if st.session_state.custom_stocks:
        st.markdown("**Added Stocks:**")
        cols = st.columns(5)
        for idx, ticker in enumerate(st.session_state.custom_stocks):
            col_idx = idx % 5
            with cols[col_idx]:
                if st.button(f"❌ {ticker}", key=f"remove_{ticker}"):
                    st.session_state.custom_stocks.remove(ticker)
                    st.rerun()
        
        st.info(f"📊 Total custom stocks: {len(st.session_state.custom_stocks)}")
    
    # Example stocks
    with st.expander("💡 Example Stock Names"):
        st.markdown("""
        **India:**
        - Reliance, TCS, HDFC Bank, Infosys, ICICI Bank
        - IRCTC, Zomato, Paytm, Nykaa
        - Tata Steel, Tata Motors, Adani Ports
        
        **US:**
        - Apple, Microsoft, Google, Amazon, Tesla
        - Netflix, Meta, Nvidia, AMD
        
        **Or use tickers directly:**
        - RELIANCE.NS, TCS.NS, AAPL, MSFT
        """)
    
    # Step 4: Execute Analysis
    st.markdown('<div class="step-header">Step 4: Execute Analysis</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
            # Get base tickers
            base_tickers = STOCK_LISTS.get(market_option, [])
            
            # Add custom stocks
            if st.session_state.custom_stocks:
                tickers = add_custom_stocks(base_tickers, st.session_state.custom_stocks)
            else:
                tickers = base_tickers
            
            if not tickers:
                st.error("❌ No stocks to analyze. Please select a market or add custom stocks.")
            else:
                st.info(f"📊 Analyzing {len(tickers)} stocks...")
                
                with st.spinner(f"Analyzing {len(tickers)} stocks... This may take a few minutes."):
                    results_df = st.session_state.analyzer.analyze_market(
                        tickers,
                        limit=top_stocks,
                        min_return=min_return
                    )
                    
                    if not results_df.empty:
                        st.session_state.analysis_results = results_df
                        st.success(f"✅ Found {len(results_df)} opportunities!")
                    else:
                        st.warning("⚠️ No stocks found matching criteria. Try lowering minimum return.")
    
    with col2:
        st.session_state.current_wishlist_name = st.text_input(
            "Wishlist Name:",
            placeholder="e.g., Morning Picks",
            help="Name for saving this analysis"
        )
    
    with col3:
        if st.button("💾 Save as Wishlist", use_container_width=True):
            if not st.session_state.current_wishlist_name:
                st.error("❌ Please enter a wishlist name")
            else:
                success = st.session_state.wishlist_manager.save_wishlist(
                    name=st.session_state.current_wishlist_name,
                    market=market_option,
                    min_return=min_return,
                    custom_stocks=st.session_state.custom_stocks,
                    description=f"Top {top_stocks} stocks with {min_return}% min return"
                )
                
                if success:
                    st.success(f"✅ Saved as '{st.session_state.current_wishlist_name}'")
                else:
                    st.error("❌ Error saving wishlist")
    
    # Display Results
    if st.session_state.analysis_results is not None and not st.session_state.analysis_results.empty:
        st.markdown("---")
        st.markdown('<div class="step-header">📊 Analysis Results</div>', unsafe_allow_html=True)
        
        results_df = st.session_state.analysis_results
        
        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Stocks Found", len(results_df))
        with col2:
            avg_score = results_df['total_score'].mean()
            st.metric("Avg Score", f"{avg_score:.1f}/100")
        with col3:
            avg_return = results_df['expected_return_max'].mean()
            st.metric("Avg Max Return", f"{avg_return:.2f}%")
        with col4:
            buy_signals = len(results_df[results_df['recommendation'] == 'BUY'])
            st.metric("BUY Signals", buy_signals)
        
        # Results table
        st.dataframe(
            results_df[[
                'symbol', 'name', 'price', 'total_score', 'recommendation',
                'expected_return_min', 'expected_return_max',
                'target_1', 'target_2', 'target_3', 'stop_loss', 'risk_score'
            ]].style.format({
                'price': '₹{:.2f}',
                'total_score': '{:.1f}',
                'expected_return_min': '{:.2f}%',
                'expected_return_max': '{:.2f}%',
                'target_1': '₹{:.2f}',
                'target_2': '₹{:.2f}',
                'target_3': '₹{:.2f}',
                'stop_loss': '₹{:.2f}',
                'risk_score': '{:.1f}'
            }),
            use_container_width=True,
            height=400
        )
        
        # Download button
        csv = results_df.to_csv(index=False)
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name=f"analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

# ============================================================================
# MODE 2: MY WISHLISTS
# ============================================================================
elif mode == "📋 My Wishlists":
    st.markdown('<div class="step-header">📋 Saved Wishlists</div>', unsafe_allow_html=True)
    
    wishlists = st.session_state.wishlist_manager.get_all_wishlists()
    
    if not wishlists:
        st.info("📝 No wishlists saved yet. Create one in 'New Analysis' mode!")
    else:
        # List all wishlists
        for wishlist_id, wishlist in wishlists.items():
            with st.expander(f"📊 {wishlist['name']}", expanded=False):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.write(f"**Market:** {wishlist['market']}")
                    st.write(f"**Min Return:** {wishlist['min_return']}%")
                    st.write(f"**Custom Stocks:** {len(wishlist['custom_stocks'])}")
                    if wishlist['custom_stocks']:
                        st.write(f"*{', '.join(wishlist['custom_stocks'][:5])}...*")
                    st.write(f"**Created:** {wishlist['created_at'][:10]}")
                    st.write(f"**Last Used:** {wishlist['last_used'][:10]}")
                
                with col2:
                    if st.button("▶️ Run", key=f"run_{wishlist_id}"):
                        # Load wishlist and run analysis
                        st.session_state.custom_stocks = wishlist['custom_stocks']
                        st.info("Wishlist loaded! Switch to 'New Analysis' to run.")
                    
                    if st.button("🗑️ Delete", key=f"del_{wishlist_id}"):
                        if st.session_state.wishlist_manager.delete_wishlist(wishlist_id):
                            st.success("Deleted!")
                            st.rerun()
                
                # Email subscription
                st.markdown("---")
                st.markdown("**📧 Email Notifications**")
                
                subscription = st.session_state.wishlist_manager.get_subscription(wishlist_id)
                
                if subscription and subscription.get('active'):
                    st.success(f"✅ Subscribed: {subscription['email']}")
                    if st.button("🔕 Unsubscribe", key=f"unsub_{wishlist_id}"):
                        st.session_state.wishlist_manager.unsubscribe(wishlist_id)
                        st.success("Unsubscribed!")
                        st.rerun()
                else:
                    email = st.text_input(
                        "Email Address:",
                        key=f"email_{wishlist_id}",
                        placeholder="your@email.com"
                    )
                    
                    market_for_timing = st.selectbox(
                        "Market (for timing):",
                        ["India", "US", "Hong Kong"],
                        key=f"market_{wishlist_id}"
                    )
                    
                    # Show market timing info
                    market_status = get_market_status(market_for_timing)
                    st.info(f"📅 Notifications sent at {market_status['notification_time']} {market_status['timezone']}")
                    st.caption(f"Market opens: {market_status['open_time']} | Closes: {market_status['close_time']}")
                    
                    if st.button("🔔 Subscribe", key=f"sub_{wishlist_id}"):
                        if email:
                            success = st.session_state.wishlist_manager.subscribe(
                                wishlist_id,
                                email,
                                market_for_timing
                            )
                            if success:
                                st.success(f"✅ Subscribed! You'll receive alerts at {market_status['notification_time']}")
                                st.rerun()
                        else:
                            st.error("Please enter email address")

# ============================================================================
# MODE 3: SETTINGS
# ============================================================================
elif mode == "⚙️ Settings":
    st.markdown('<div class="step-header">⚙️ Email Configuration</div>', unsafe_allow_html=True)
    
    st.info("📧 Configure email settings to receive wishlist notifications")
    
    sender_email = st.text_input(
        "Sender Email (Gmail):",
        placeholder="your@gmail.com",
        help="Gmail address to send notifications from"
    )
    
    sender_password = st.text_input(
        "App Password:",
        type="password",
        help="Gmail App Password (not your regular password)"
    )
    
    if st.button("💾 Save Email Settings"):
        if sender_email and sender_password:
            st.session_state.email_notifier.configure(sender_email, sender_password)
            st.success("✅ Email settings saved!")
        else:
            st.error("Please fill all fields")
    
    st.markdown("---")
    st.markdown("**📚 How to get Gmail App Password:**")
    st.markdown("""
    1. Go to Google Account settings
    2. Security → 2-Step Verification
    3. App passwords
    4. Generate new app password
    5. Copy and paste here
    """)
    
    st.markdown("---")
    st.markdown('<div class="step-header">📊 Market Timings</div>', unsafe_allow_html=True)
    
    for market in ["India", "US", "Hong Kong"]:
        status = get_market_status(market)
        with st.expander(f"{market} Market"):
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Timezone:** {status['timezone']}")
                st.write(f"**Current Time:** {status['current_time']}")
                st.write(f"**Trading Day:** {'Yes' if status['is_trading_day'] else 'No'}")
            with col2:
                st.write(f"**Market Status:** {'🟢 Open' if status['is_open'] else '🔴 Closed'}")
                st.write(f"**Opens:** {status['open_time']}")
                st.write(f"**Closes:** {status['close_time']}")
                st.write(f"**Alert Time:** {status['notification_time']}")

# Footer
st.markdown("---")
st.caption("💡 **Tip:** Save your analysis as a wishlist and subscribe to get daily email alerts before market opens!")
