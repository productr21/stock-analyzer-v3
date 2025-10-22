"""
Indian Stock Analyzer - Streamlit Dashboard
Main application interface
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import config
from stock_analyzer import StockAnalyzer
from utils.stock_data import StockDataFetcher


# Page configuration
st.set_page_config(
    page_title="Indian Stock Analyzer",
    page_icon="📈",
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
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .buy-signal {
        color: #00cc00;
        font-weight: bold;
    }
    .sell-signal {
        color: #ff0000;
        font-weight: bold;
    }
    .hold-signal {
        color: #ff9900;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_data(ttl=config.CACHE_DURATION_MINUTES * 60)
def load_recommendations():
    """Load latest stock recommendations"""
    analyzer = StockAnalyzer()
    return analyzer.get_latest_recommendations()


def run_analysis():
    """Run fresh analysis"""
    with st.spinner("Analyzing stocks... This may take several minutes..."):
        analyzer = StockAnalyzer()
        results = analyzer.scan_and_analyze_all_stocks()
        return results


def display_stock_card(stock_data):
    """Display individual stock recommendation card"""
    # Determine color based on recommendation
    rec_color = {
        'BUY': '#00cc00',
        'HOLD': '#ff9900',
        'SELL': '#ff0000'
    }.get(stock_data['recommendation'], '#666666')
    
    # Risk level
    risk_score = stock_data['risk_score']
    if risk_score < 30:
        risk_level = 'LOW'
        risk_color = '#00cc00'
    elif risk_score < 60:
        risk_level = 'MEDIUM'
        risk_color = '#ff9900'
    else:
        risk_level = 'HIGH'
        risk_color = '#ff0000'
    
    # Trading horizon label
    horizon_labels = {
        'DAY_TRADE': '📊 Day Trade',
        'SWING_TRADE': '📈 Swing Trade (1 Week)',
        'SHORT_TERM': '📅 Short Term (1 Month)',
        'LONG_TERM': '🎯 Long Term (3+ Months)'
    }
    horizon_label = horizon_labels.get(stock_data['trading_horizon'], stock_data['trading_horizon'])
    
    with st.container():
        st.markdown(f"""
            <div style='border: 2px solid {rec_color}; border-radius: 10px; padding: 20px; margin: 10px 0;'>
                <h3 style='color: {rec_color};'>{stock_data['company_name']}</h3>
                <p><strong>Symbol:</strong> {stock_data['symbol']}</p>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Current Price", f"₹{stock_data['current_price']:.2f}")
            st.metric("Total Score", f"{stock_data['total_score']:.1f}/100")
        
        with col2:
            st.metric("Expected Return", f"{stock_data['expected_return']:.2f}%")
            st.markdown(f"**Recommendation:** <span style='color: {rec_color}; font-size: 1.2em;'>{stock_data['recommendation']}</span>", unsafe_allow_html=True)
        
        with col3:
            st.metric("Risk Level", risk_level, delta=None)
            st.markdown(f"<span style='color: {risk_color};'>Risk Score: {risk_score:.1f}</span>", unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"**Trading Style:**")
            st.markdown(f"{horizon_label}")
        
        # Recommendation Explanation
        if 'explanation' in stock_data and stock_data['explanation']:
            st.markdown("### 💡 Why This Recommendation?")
            st.markdown(stock_data['explanation'])
        
        # Targets and Stop Loss
        st.markdown("### 🎯 Targets & Stop Loss")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Target 1", f"₹{stock_data['target_1']:.2f}", 
                     delta=f"+{((stock_data['target_1']/stock_data['current_price']-1)*100):.1f}%")
        with col2:
            st.metric("Target 2", f"₹{stock_data['target_2']:.2f}",
                     delta=f"+{((stock_data['target_2']/stock_data['current_price']-1)*100):.1f}%")
        with col3:
            st.metric("Target 3", f"₹{stock_data['target_3']:.2f}",
                     delta=f"+{((stock_data['target_3']/stock_data['current_price']-1)*100):.1f}%")
        with col4:
            st.metric("Stop Loss", f"₹{stock_data['stop_loss']:.2f}",
                     delta=f"{((stock_data['stop_loss']/stock_data['current_price']-1)*100):.1f}%")
        
        # Score breakdown
        with st.expander("📊 Detailed Score Breakdown"):
            score_col1, score_col2 = st.columns(2)
            
            with score_col1:
                st.markdown("**Individual Scores:**")
                st.write(f"🔧 Technical: {stock_data['technical_score']:.1f}/100")
                st.write(f"💭 Sentiment: {stock_data['sentiment_score']:.1f}/100")
                st.write(f"📰 News: {stock_data['news_score']:.1f}/100")
            
            with score_col2:
                st.write(f"📊 Fundamental: {stock_data['fundamental_score']:.1f}/100")
                st.write(f"📈 Volume: {stock_data['volume_score']:.1f}/100")
                st.write(f"⚡ Momentum: {stock_data['momentum_score']:.1f}/100")
            
            # Score visualization
            scores_df = pd.DataFrame({
                'Category': ['Technical', 'Sentiment', 'News', 'Fundamental', 'Volume', 'Momentum'],
                'Score': [
                    stock_data['technical_score'],
                    stock_data['sentiment_score'],
                    stock_data['news_score'],
                    stock_data['fundamental_score'],
                    stock_data['volume_score'],
                    stock_data['momentum_score']
                ]
            })
            
            fig = px.bar(scores_df, x='Category', y='Score', 
                        title='Score Breakdown',
                        color='Score',
                        color_continuous_scale='RdYlGn')
            fig.update_layout(height=300)
            # Use index if available for truly unique keys
            chart_key = f"score_chart_{stock_data.get('_display_idx', '')}_{stock_data['symbol']}"
            st.plotly_chart(fig, use_container_width=True, key=chart_key)
        
        st.markdown("---")


def main():
    """Main application"""
    
    # Header
    st.markdown("<h1 class='main-header'>📈 Indian Stock Analyzer</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.2rem;'>AI-Powered Stock Recommendations for Indian Market</p>", unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/color/96/000000/india.png", width=100)
        st.title("Settings")
        
        st.markdown("### Filters")
        max_price = st.slider("Max Stock Price (₹)", 100, 1000, config.MAX_STOCK_PRICE, 50)
        min_return = st.slider("Min Expected Return (%)", 5, 30, config.MIN_RETURN_THRESHOLD, 5)
        
        st.markdown("### Analysis")
        if st.button("🔄 Run Fresh Analysis", use_container_width=True):
            st.session_state['run_analysis'] = True
        
        st.markdown("---")
        st.markdown("### About")
        st.info("""
        This app analyzes Indian stocks using:
        - Multi-timeframe technical analysis
        - Sentiment analysis (Twitter, News)
        - Fundamental analysis
        - News aggregation
        - AI-based scoring
        """)
        
        st.markdown("### Criteria")
        st.write(f"- Price: Under ₹{max_price}")
        st.write(f"- Min Return: {min_return}%+")
        st.write(f"- Timeframe: 15min to Daily")
        st.write(f"- Top Picks: {config.TOP_RECOMMENDATIONS}")
    
    # Main content
    tab1, tab2, tab3 = st.tabs(["📊 Top Recommendations", "🔍 Stock Search", "📈 Analytics"])
    
    with tab1:
        st.markdown("## 🏆 Top 10 Stock Recommendations")
        st.markdown(f"*Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        
        # Run analysis if requested
        if st.session_state.get('run_analysis', False):
            recommendations = run_analysis()
            st.session_state['run_analysis'] = False
            st.success("✅ Analysis complete!")
        else:
            # Load cached recommendations
            recommendations = load_recommendations()
        
        if recommendations is not None and not recommendations.empty:
            # Summary metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                avg_score = recommendations['total_score'].mean()
                st.metric("Avg Score", f"{avg_score:.1f}/100")
            
            with col2:
                avg_return = recommendations['expected_return'].mean()
                st.metric("Avg Expected Return", f"{avg_return:.2f}%")
            
            with col3:
                buy_count = len(recommendations[recommendations['recommendation'] == 'BUY'])
                st.metric("BUY Signals", buy_count)
            
            with col4:
                avg_risk = recommendations['risk_score'].mean()
                st.metric("Avg Risk Score", f"{avg_risk:.1f}/100")
            
            st.markdown("---")
            
            # Display each stock
            for idx, row in recommendations.iterrows():
                # Add index to row data for unique keys
                row_with_idx = row.to_dict()
                row_with_idx['_display_idx'] = idx
                display_stock_card(row_with_idx)
        else:
            st.warning("No recommendations available. Click 'Run Fresh Analysis' to generate recommendations.")
            st.info("💡 First-time analysis may take 10-15 minutes as it analyzes multiple stocks.")
    
    with tab2:
        st.markdown("## 🔍 Search Individual Stock")
        
        col1, col2 = st.columns([3, 1])
        with col1:
            stock_symbol = st.text_input("Enter Stock Symbol (e.g., TATASTEEL.NS)", "")
        with col2:
            search_button = st.button("Search", use_container_width=True)
        
        if search_button and stock_symbol:
            with st.spinner(f"Analyzing {stock_symbol}..."):
                analyzer = StockAnalyzer()
                result = analyzer.analyze_stock(stock_symbol, stock_symbol.replace('.NS', ''))
                
                if result:
                    display_stock_card(result)
                else:
                    st.error("Could not analyze this stock. Please check the symbol and try again.")
    
    with tab3:
        st.markdown("## 📈 Market Analytics")
        
        if recommendations is not None and not recommendations.empty:
            # Score distribution
            st.markdown("### Score Distribution")
            fig = px.histogram(recommendations, x='total_score', nbins=20,
                             title='Distribution of Total Scores',
                             labels={'total_score': 'Total Score'})
            st.plotly_chart(fig, use_container_width=True, key="score_distribution_chart")
            
            # Risk vs Return scatter
            st.markdown("### Risk vs Expected Return")
            fig = px.scatter(recommendations, x='risk_score', y='expected_return',
                           size='total_score', color='recommendation',
                           hover_data=['symbol', 'company_name'],
                           title='Risk vs Expected Return Analysis',
                           labels={'risk_score': 'Risk Score', 'expected_return': 'Expected Return (%)'})
            st.plotly_chart(fig, use_container_width=True, key="risk_return_scatter")
            
            # Trading horizon distribution
            st.markdown("### Trading Horizon Distribution")
            horizon_counts = recommendations['trading_horizon'].value_counts()
            fig = px.pie(values=horizon_counts.values, names=horizon_counts.index,
                        title='Recommended Trading Horizons')
            st.plotly_chart(fig, use_container_width=True, key="horizon_distribution_pie")
        else:
            st.info("Run analysis to see analytics.")


if __name__ == "__main__":
    main()
