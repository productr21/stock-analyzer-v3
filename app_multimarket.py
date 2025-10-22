"""
Multi-Market Stock Analyzer Dashboard
Supports India, US, Hong Kong, and China markets
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import market_config
from multi_market_analyzer import MultiMarketAnalyzer

# Page configuration
st.set_page_config(
    page_title="Multi-Market Stock Analyzer",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .market-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
        font-weight: bold;
        margin: 0.5rem;
    }
    .india-badge { background-color: #FF9933; color: white; }
    .us-badge { background-color: #3C3B6E; color: white; }
    .hk-badge { background-color: #DE2910; color: white; }
    .china-badge { background-color: #FFDE00; color: #DE2910; }
    </style>
""", unsafe_allow_html=True)


@st.cache_data(ttl=900)  # 15 minutes cache
def analyze_market_cached(market):
    """Cached market analysis"""
    analyzer = MultiMarketAnalyzer()
    return analyzer.analyze_market(market, limit=10)


def display_market_stock_card(stock_data, market):
    """Display stock card for any market"""
    currency = market_config.MARKETS[market]['currency']
    
    # Recommendation color
    rec_color = {'BUY': '#00cc00', 'HOLD': '#ff9900', 'SELL': '#ff0000'}.get(
        stock_data['recommendation'], '#666666'
    )
    
    # Risk level
    risk_score = stock_data['risk_score']
    risk_level = 'LOW' if risk_score < 30 else ('MEDIUM' if risk_score < 60 else 'HIGH')
    risk_color = '#00cc00' if risk_score < 30 else ('#ff9900' if risk_score < 60 else '#ff0000')
    
    with st.container():
        st.markdown(f"""
            <div style='border: 2px solid {rec_color}; border-radius: 10px; padding: 20px; margin: 10px 0;'>
                <h3 style='color: {rec_color};'>{stock_data['name']}</h3>
                <p><strong>Symbol:</strong> {stock_data['symbol']} | <strong>Market:</strong> {market}</p>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Current Price", f"{currency}{stock_data['price']:.2f}")
            st.metric("Total Score", f"{stock_data['total_score']:.1f}/100")
        
        with col2:
            st.markdown(f"**Recommendation:** <span style='color: {rec_color}; font-size: 1.2em;'>{stock_data['recommendation']}</span>", unsafe_allow_html=True)
            st.metric("Technical Score", f"{stock_data['technical_score']:.1f}/100")
        
        with col3:
            st.metric("Risk Level", risk_level)
            st.markdown(f"<span style='color: {risk_color};'>Risk: {risk_score:.1f}/100</span>", unsafe_allow_html=True)
        
        with col4:
            market_specific_key = f"{market.lower()}_specific_score"
            if market_specific_key in stock_data:
                st.metric(f"{market} Score", f"{stock_data[market_specific_key]:.1f}/100")
        
        # Targets and Stop Loss
        st.markdown("### 🎯 Targets & Stop Loss")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Target 1", f"{currency}{stock_data['target_1']:.2f}")
        with col2:
            st.metric("Target 2", f"{currency}{stock_data['target_2']:.2f}")
        with col3:
            st.metric("Target 3", f"{currency}{stock_data['target_3']:.2f}")
        with col4:
            st.metric("Stop Loss", f"{currency}{stock_data['stop_loss']:.2f}")
        
        # Market-specific signals
        if 'signals' in stock_data and stock_data['signals']:
            with st.expander("📊 Market-Specific Insights"):
                for signal in stock_data['signals']:
                    st.write(f"• {signal}")
        
        st.markdown("---")


def main():
    """Main application"""
    
    # Header
    st.markdown("<h1 class='main-header'>🌍 Multi-Market Stock Analyzer</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.2rem;'>AI-Powered Stock Analysis Across Global Markets</p>", unsafe_allow_html=True)
    
    # Market badges
    st.markdown("""
        <div style='text-align: center; margin: 2rem 0;'>
            <span class='market-badge india-badge'>🇮🇳 India</span>
            <span class='market-badge us-badge'>🇺🇸 United States</span>
            <span class='market-badge hk-badge'>🇭🇰 Hong Kong</span>
            <span class='market-badge china-badge'>🇨🇳 China</span>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.title("⚙️ Settings")
        
        st.markdown("### Select Market")
        selected_market = st.selectbox(
            "Choose market to analyze",
            options=['INDIA', 'US', 'HONG_KONG', 'CHINA'],
            format_func=lambda x: market_config.MARKETS[x]['name']
        )
        
        st.markdown("---")
        
        if st.button("🔄 Run Fresh Analysis", use_container_width=True):
            st.session_state['run_analysis'] = True
            st.session_state['selected_market'] = selected_market
        
        st.markdown("---")
        st.markdown("### Market Info")
        market_info = market_config.MARKETS[selected_market]
        st.info(f"""
        **{market_info['name']}**
        - Currency: {market_info['currency']}
        - Max Price: {market_info['currency']}{market_info['max_price']}
        - Trading Hours: {market_info['trading_hours']}
        """)
        
        st.markdown("### Focus Areas")
        for area in market_info['focus_areas']:
            st.write(f"✓ {area}")
    
    # Main content with market tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "🇮🇳 India", 
        "🇺🇸 United States", 
        "🇭🇰 Hong Kong", 
        "🇨🇳 China"
    ])
    
    # India Tab
    with tab1:
        st.markdown("## 🇮🇳 Indian Market - Top Recommendations")
        st.markdown(f"*Analysis focuses on: Technical, Sentiment, News, Fundamentals*")
        
        if st.session_state.get('run_analysis') and st.session_state.get('selected_market') == 'INDIA':
            with st.spinner("Analyzing Indian market... This may take 10-15 minutes..."):
                recommendations = analyze_market_cached('INDIA')
                st.session_state['india_results'] = recommendations
                st.session_state['run_analysis'] = False
        
        recommendations = st.session_state.get('india_results', pd.DataFrame())
        
        if not recommendations.empty:
            st.success(f"✅ Found {len(recommendations)} top recommendations")
            for idx, row in recommendations.iterrows():
                row_dict = row.to_dict()
                row_dict['_display_idx'] = idx
                display_market_stock_card(row_dict, 'INDIA')
        else:
            st.info("Click 'Run Fresh Analysis' in the sidebar to analyze Indian stocks")
    
    # US Tab
    with tab2:
        st.markdown("## 🇺🇸 US Market - Top Recommendations")
        st.markdown(f"*Analysis focuses on: SEC Filings, Insider Trading, Earnings, M&A, Analyst Ratings*")
        
        if st.session_state.get('run_analysis') and st.session_state.get('selected_market') == 'US':
            with st.spinner("Analyzing US market... This may take 5-10 minutes..."):
                recommendations = analyze_market_cached('US')
                st.session_state['us_results'] = recommendations
                st.session_state['run_analysis'] = False
        
        recommendations = st.session_state.get('us_results', pd.DataFrame())
        
        if not recommendations.empty:
            st.success(f"✅ Found {len(recommendations)} top recommendations")
            for idx, row in recommendations.iterrows():
                row_dict = row.to_dict()
                row_dict['_display_idx'] = idx
                display_market_stock_card(row_dict, 'US')
        else:
            st.info("Click 'Run Fresh Analysis' and select US market to analyze US stocks")
    
    # Hong Kong Tab
    with tab3:
        st.markdown("## 🇭🇰 Hong Kong Market - Top Recommendations")
        st.markdown(f"*Analysis focuses on: HKEX Filings, Mainland Policy, Connect Flow, Regulations*")
        
        if st.session_state.get('run_analysis') and st.session_state.get('selected_market') == 'HONG_KONG':
            with st.spinner("Analyzing Hong Kong market... This may take 5-10 minutes..."):
                recommendations = analyze_market_cached('HONG_KONG')
                st.session_state['hk_results'] = recommendations
                st.session_state['run_analysis'] = False
        
        recommendations = st.session_state.get('hk_results', pd.DataFrame())
        
        if not recommendations.empty:
            st.success(f"✅ Found {len(recommendations)} top recommendations")
            for idx, row in recommendations.iterrows():
                row_dict = row.to_dict()
                row_dict['_display_idx'] = idx
                display_market_stock_card(row_dict, 'HONG_KONG')
        else:
            st.info("Click 'Run Fresh Analysis' and select Hong Kong market")
    
    # China Tab
    with tab4:
        st.markdown("## 🇨🇳 China Market - Top Recommendations")
        st.markdown(f"*Analysis focuses on: Government Policy, CSRC Regulations, SOE Status, Sector Trends*")
        
        if st.session_state.get('run_analysis') and st.session_state.get('selected_market') == 'CHINA':
            with st.spinner("Analyzing China market... This may take 5-10 minutes..."):
                recommendations = analyze_market_cached('CHINA')
                st.session_state['china_results'] = recommendations
                st.session_state['run_analysis'] = False
        
        recommendations = st.session_state.get('china_results', pd.DataFrame())
        
        if not recommendations.empty:
            st.success(f"✅ Found {len(recommendations)} top recommendations")
            for idx, row in recommendations.iterrows():
                row_dict = row.to_dict()
                row_dict['_display_idx'] = idx
                display_market_stock_card(row_dict, 'CHINA')
        else:
            st.info("Click 'Run Fresh Analysis' and select China market")


if __name__ == "__main__":
    main()
