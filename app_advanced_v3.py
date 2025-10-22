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
    page_title="Advanced Stock Analyzer v3",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with IDE-style panel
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
    .detail-panel {
        background-color: #f8f9fa;
        border-left: 3px solid #1f77b4;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .strength-item {
        color: #28a745;
        padding: 5px 0;
    }
    .weakness-item {
        color: #dc3545;
        padding: 5px 0;
    }
    .timeline-badge {
        display: inline-block;
        padding: 3px 8px;
        border-radius: 12px;
        font-size: 0.85em;
        font-weight: bold;
        margin: 2px;
    }
    .timeline-fast {
        background-color: #28a745;
        color: white;
    }
    .timeline-medium {
        background-color: #ffc107;
        color: black;
    }
    .timeline-slow {
        background-color: #dc3545;
        color: white;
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
if 'selected_stock' not in st.session_state:
    st.session_state.selected_stock = None
if 'show_detail_panel' not in st.session_state:
    st.session_state.show_detail_panel = False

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


def get_timeline_badge_class(category: str) -> str:
    """Get CSS class for timeline badge"""
    if "Under 15" in category or "15-30" in category:
        return "timeline-fast"
    elif "30-60" in category or "60-90" in category:
        return "timeline-medium"
    else:
        return "timeline-slow"


def display_detailed_analysis(stock_data: dict):
    """Display detailed analysis in side panel"""
    st.markdown("### 📊 Detailed Analysis")
    st.markdown(f"**{stock_data['name']} ({stock_data['symbol']})**")
    st.markdown("---")
    
    # Executive Summary
    detailed = stock_data.get('detailed_analysis', {})
    if detailed:
        st.markdown("#### 📝 Executive Summary")
        st.info(detailed.get('summary', 'No summary available'))
        
        # Key Metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Score", f"{stock_data['total_score']:.1f}/100")
        with col2:
            rec_color = "🟢" if stock_data['recommendation'] == 'BUY' else "🔴" if stock_data['recommendation'] == 'SELL' else "🟡"
            st.metric("Recommendation", f"{rec_color} {stock_data['recommendation']}")
        with col3:
            st.metric("Risk", f"{stock_data['risk_score']:.1f}/100")
        
        st.markdown("---")
        
        # Strengths
        strengths = detailed.get('strengths', [])
        if strengths:
            st.markdown("#### ✅ Strengths")
            for strength in strengths:
                st.markdown(f'<div class="strength-item">• {strength}</div>', unsafe_allow_html=True)
            st.markdown("")
        
        # Weaknesses
        weaknesses = detailed.get('weaknesses', [])
        if weaknesses:
            st.markdown("#### ⚠️ Weaknesses")
            for weakness in weaknesses:
                st.markdown(f'<div class="weakness-item">• {weakness}</div>', unsafe_allow_html=True)
            st.markdown("")
        
        # Reasons for Recommendation
        reasons = detailed.get('reasons', [])
        if reasons:
            st.markdown("#### 🎯 Key Reasons")
            for reason in reasons:
                st.markdown(f"• {reason}")
        
        st.markdown("---")
        
        # Price Targets with Timeline
        st.markdown("#### 🎯 Price Targets & Timeline")
        
        targets_data = [
            ("T1 (2%)", stock_data['target_1'], stock_data.get('timeline_t1', 'N/A'), stock_data.get('days_to_t1', 0)),
            ("T2 (5%)", stock_data['target_2'], stock_data.get('timeline_t2', 'N/A'), stock_data.get('days_to_t2', 0)),
            ("T3 (Max)", stock_data['target_3'], stock_data.get('timeline_t3', 'N/A'), stock_data.get('days_to_t3', 0)),
        ]
        
        for label, price, timeline, days in targets_data:
            badge_class = get_timeline_badge_class(timeline)
            st.markdown(f"""
            **{label}:** ₹{price:.2f}  
            <span class="timeline-badge {badge_class}">{timeline} (~{days} days)</span>
            """, unsafe_allow_html=True)
            st.markdown("")
        
        st.markdown(f"**Stop Loss:** ₹{stock_data['stop_loss']:.2f}")
        
        st.markdown("---")
        
        # Technical Indicators
        st.markdown("#### 📈 Technical Indicators")
        indicators = stock_data.get('indicators', {})
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("RSI", f"{indicators.get('rsi', 0):.1f}")
            st.metric("MACD", f"{indicators.get('macd', 0):.2f}")
        with col2:
            st.metric("SMA 20", f"₹{indicators.get('sma_20', 0):.2f}")
            st.metric("SMA 50", f"₹{indicators.get('sma_50', 0):.2f}")
        
        # Candlestick Patterns
        patterns = stock_data.get('candlestick_patterns', {})
        if patterns:
            st.markdown("---")
            st.markdown("#### 🕯️ Candlestick Patterns")
            st.write(f"**Trend:** {patterns.get('trend', 'N/A')}")
            st.write(f"**Strength:** {patterns.get('pattern_strength', 0):.1f}/100")
            
            if patterns.get('bullish_patterns'):
                st.success(f"**Bullish:** {', '.join(patterns['bullish_patterns'][:3])}")
            if patterns.get('bearish_patterns'):
                st.error(f"**Bearish:** {', '.join(patterns['bearish_patterns'][:3])}")
        
        # Insider Analysis
        insider_analysis = stock_data.get('insider_analysis')
        if insider_analysis and insider_analysis.get('data_available'):
            st.markdown("---")
            st.markdown("#### 👔 Insider Trading Analysis")
            
            # Insider Score
            insider_score = insider_analysis['insider_score']
            col1, col2, col3 = st.columns(3)
            with col1:
                score_color = "🟢" if insider_score >= 60 else "🔴" if insider_score < 40 else "🟡"
                st.metric("Insider Score", f"{score_color} {insider_score:.1f}/100")
            with col2:
                st.metric("Purchases", insider_analysis['purchases'])
            with col3:
                st.metric("Sales", insider_analysis['sales'])
            
            # Summary
            st.info(insider_analysis['summary'])
            
            # Bullish Signals
            if insider_analysis.get('bullish_signals'):
                st.markdown("**✅ Bullish Insider Signals:**")
                for signal in insider_analysis['bullish_signals'][:3]:
                    st.markdown(f"• {signal}")
            
            # Bearish Signals
            if insider_analysis.get('bearish_signals'):
                st.markdown("**⚠️ Bearish Insider Signals:**")
                for signal in insider_analysis['bearish_signals'][:3]:
                    st.markdown(f"• {signal}")
            
            # Key Insiders Buying
            if insider_analysis.get('key_insiders_buying'):
                with st.expander("📈 Key Insiders Buying"):
                    for insider in insider_analysis['key_insiders_buying'][:5]:
                        st.write(f"**{insider['role']}**: {insider['shares']:,} shares (${insider['value']:,.0f})")
                        st.caption(f"Date: {insider['date']}")
            
            # Key Insiders Selling
            if insider_analysis.get('key_insiders_selling'):
                with st.expander("📉 Key Insiders Selling"):
                    for insider in insider_analysis['key_insiders_selling'][:5]:
                        st.write(f"**{insider['role']}**: {insider['shares']:,} shares (${insider['value']:,.0f})")
                        st.caption(f"Date: {insider['date']} (may be planned sale)")
        elif insider_analysis:
            st.markdown("---")
            st.markdown("#### 👔 Insider Trading Analysis")
            st.warning("No insider transaction data available for this stock")


# Main header
st.markdown('<h1 class="main-header">📈 Advanced Stock Analyzer v3</h1>', unsafe_allow_html=True)
st.markdown("**Detailed Analysis • Timeline Predictions • IDE-Style Panel**")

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
    # Check if detail panel should be shown
    if st.session_state.show_detail_panel and st.session_state.selected_stock:
        # Split layout: Main content (60%) + Detail Panel (40%)
        main_col, detail_col = st.columns([6, 4])
        
        with detail_col:
            st.markdown("### 📋 Analysis Details")
            if st.button("✖️ Close Panel", key="close_panel"):
                st.session_state.show_detail_panel = False
                st.session_state.selected_stock = None
                st.rerun()
            
            st.markdown("---")
            display_detailed_analysis(st.session_state.selected_stock)
        
        with main_col:
            show_analysis_interface = True
    else:
        # Full width layout
        show_analysis_interface = True
        main_col = st.container()
        
        with main_col:
            pass  # Content will be added below
    
    # Analysis interface (in main_col context)
    with main_col if st.session_state.show_detail_panel else st.container():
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
        
        # Step 2: Minimum Return & Time Horizon
        st.markdown('<div class="step-header">Step 2: Set Return & Time Horizon</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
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
        
        # Time Horizon Selection
        st.markdown("**⏱️ Time Horizon (When do you want returns?)**")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            time_horizon_type = st.radio(
                "Select Type:",
                ["All Timeframes", "Short-Term", "Long-Term", "Custom Days"],
                help="Filter stocks by how quickly they can reach targets"
            )
        
        with col2:
            if time_horizon_type == "Short-Term":
                short_term_option = st.selectbox(
                    "Short-Term Period:",
                    ["2 days", "Under 15 days", "15-30 days"],
                    help="Quick trades and day trading"
                )
                # Convert to max_days
                if short_term_option == "2 days":
                    max_days = 2
                elif short_term_option == "Under 15 days":
                    max_days = 15
                else:  # 15-30 days
                    max_days = 30
                time_horizon = 'all'
            elif time_horizon_type == "Long-Term":
                long_term_option = st.selectbox(
                    "Long-Term Period:",
                    ["30-60 days", "60-90 days", "90-180 days", "180-360 days", "360+ days"],
                    help="Position trading and investing"
                )
                # Convert to time_horizon
                if long_term_option == "30-60 days":
                    time_horizon = 'all'
                    max_days = 60
                elif long_term_option == "60-90 days":
                    time_horizon = 'all'
                    max_days = 90
                elif long_term_option == "90-180 days":
                    time_horizon = 'all'
                    max_days = 180
                elif long_term_option == "180-360 days":
                    time_horizon = 'all'
                    max_days = 360
                else:  # 360+ days
                    time_horizon = 'long'
                    max_days = None
            elif time_horizon_type == "Custom Days":
                max_days = st.number_input(
                    "Maximum Days:",
                    min_value=1,
                    max_value=720,
                    value=30,
                    step=5,
                    help="Custom number of days to reach target"
                )
                time_horizon = 'all'
            else:  # All Timeframes
                time_horizon = 'all'
                max_days = None
        
        with col3:
            # Show what this means
            if time_horizon_type == "Short-Term":
                st.info(f"🎯 **Day Trading / Swing**\nFind stocks that can reach target in {short_term_option}")
            elif time_horizon_type == "Long-Term":
                st.info(f"📊 **Position Trading**\nFind stocks for {long_term_option} horizon")
            elif time_horizon_type == "Custom Days":
                st.info(f"⏱️ **Custom Timeline**\nStocks reaching target in ≤{max_days} days")
            else:
                st.info("🌐 **All Timeframes**\nNo time restrictions")
        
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
                    validator = st.session_state.stock_validator
                    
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
        
        # Step 4: Execute Analysis
        st.markdown('<div class="step-header">Step 4: Execute Analysis</div>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
                base_tickers = STOCK_LISTS.get(market_option, [])
                
                if st.session_state.custom_stocks:
                    tickers = add_custom_stocks(base_tickers, st.session_state.custom_stocks)
                else:
                    tickers = base_tickers
                
                if not tickers:
                    st.error("❌ No stocks to analyze. Please select a market or add custom stocks.")
                else:
                    # Show analysis info
                    info_msg = f"📊 Analyzing {len(tickers)} stocks with {min_return}% min return"
                    if time_horizon_type != "All Timeframes":
                        if time_horizon_type == "Short-Term":
                            info_msg += f" in {short_term_option}"
                        elif time_horizon_type == "Long-Term":
                            info_msg += f" in {long_term_option}"
                        else:
                            info_msg += f" in ≤{max_days} days"
                    st.info(info_msg)
                    
                    with st.spinner(f"Analyzing {len(tickers)} stocks... This may take a few minutes."):
                        results_df = st.session_state.analyzer.analyze_market(
                            tickers,
                            limit=top_stocks,
                            min_return=min_return,
                            time_horizon=time_horizon,
                            max_days=max_days
                        )
                        
                        if not results_df.empty:
                            st.session_state.analysis_results = results_df
                            success_msg = f"✅ Found {len(results_df)} opportunities"
                            if time_horizon_type != "All Timeframes":
                                success_msg += f" matching your timeline!"
                            else:
                                success_msg += "!"
                            st.success(success_msg)
                        else:
                            st.warning("⚠️ No stocks found matching criteria. Try:\n- Lowering minimum return\n- Increasing time horizon\n- Selecting 'All Timeframes'")
        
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
            col1, col2, col3, col4, col5 = st.columns(5)
            with col1:
                st.metric("Stocks Found", len(results_df))
            with col2:
                avg_score = results_df['total_score'].mean()
                st.metric("Avg Score", f"{avg_score:.1f}/100")
            with col3:
                if 'insider_score' in results_df.columns:
                    avg_insider = results_df['insider_score'].mean()
                    st.metric("Avg Insider", f"{avg_insider:.1f}/100")
                else:
                    st.metric("Avg Insider", "N/A")
            with col4:
                avg_return = results_df['expected_return_max'].mean()
                st.metric("Avg Max Return", f"{avg_return:.2f}%")
            with col5:
                buy_signals = len(results_df[results_df['recommendation'] == 'BUY'])
                st.metric("BUY Signals", buy_signals)
            
            # Results table with clickable rows
            st.markdown("**Click on any row to see detailed analysis →**")
            
            # Create display dataframe
            columns_to_show = [
                'symbol', 'name', 'price', 'total_score', 'insider_score', 'recommendation',
                'expected_return_min', 'expected_return_max',
                'target_1', 'target_2', 'target_3', 'timeline_t1', 'timeline_t2', 'timeline_t3',
                'stop_loss', 'risk_score'
            ]
            # Only include insider_score if available
            available_columns = [col for col in columns_to_show if col in results_df.columns]
            display_df = results_df[available_columns].copy()
            
            # Display table
            format_dict = {
                'price': '₹{:.2f}',
                'total_score': '{:.1f}',
                'expected_return_min': '{:.2f}%',
                'expected_return_max': '{:.2f}%',
                'target_1': '₹{:.2f}',
                'target_2': '₹{:.2f}',
                'target_3': '₹{:.2f}',
                'stop_loss': '₹{:.2f}',
                'risk_score': '{:.1f}'
            }
            if 'insider_score' in display_df.columns:
                format_dict['insider_score'] = '{:.1f}'
            
            st.dataframe(
                display_df.style.format(format_dict),
                use_container_width=True,
                height=400
            )
            
            # Stock selection for detailed view
            st.markdown("---")
            col1, col2 = st.columns([3, 1])
            with col1:
                selected_symbol = st.selectbox(
                    "Select stock for detailed analysis:",
                    options=results_df['symbol'].tolist(),
                    format_func=lambda x: f"{x} - {results_df[results_df['symbol']==x]['name'].iloc[0]}"
                )
            
            with col2:
                if st.button("📋 Show Details", use_container_width=True, type="primary"):
                    selected_data = results_df[results_df['symbol'] == selected_symbol].iloc[0].to_dict()
                    st.session_state.selected_stock = selected_data
                    st.session_state.show_detail_panel = True
                    st.rerun()
            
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
st.caption("💡 **Tip:** Click on any stock to see detailed analysis with reasons and timeline predictions!")
