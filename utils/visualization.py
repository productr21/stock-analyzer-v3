"""
Visualization utilities for stock analysis
"""
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd


def create_candlestick_chart(df, title="Stock Price"):
    """
    Create candlestick chart with volume
    """
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        subplot_titles=(title, 'Volume'),
        row_heights=[0.7, 0.3]
    )
    
    # Candlestick
    fig.add_trace(
        go.Candlestick(
            x=df.index,
            open=df['Open'],
            high=df['High'],
            low=df['Low'],
            close=df['Close'],
            name='Price'
        ),
        row=1, col=1
    )
    
    # Volume bars
    colors = ['red' if row['Close'] < row['Open'] else 'green' 
              for idx, row in df.iterrows()]
    
    fig.add_trace(
        go.Bar(
            x=df.index,
            y=df['Volume'],
            name='Volume',
            marker_color=colors
        ),
        row=2, col=1
    )
    
    fig.update_layout(
        xaxis_rangeslider_visible=False,
        height=600,
        showlegend=False
    )
    
    return fig


def create_technical_indicators_chart(df, indicators=['EMA_9', 'EMA_21', 'SMA_50']):
    """
    Create chart with technical indicators
    """
    fig = go.Figure()
    
    # Price line
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df['Close'],
            name='Close Price',
            line=dict(color='blue', width=2)
        )
    )
    
    # Add indicators
    colors = ['orange', 'red', 'green', 'purple', 'brown']
    for idx, indicator in enumerate(indicators):
        if indicator in df.columns:
            fig.add_trace(
                go.Scatter(
                    x=df.index,
                    y=df[indicator],
                    name=indicator,
                    line=dict(color=colors[idx % len(colors)], width=1)
                )
            )
    
    fig.update_layout(
        title='Price with Technical Indicators',
        xaxis_title='Date',
        yaxis_title='Price',
        height=500,
        hovermode='x unified'
    )
    
    return fig


def create_rsi_chart(df):
    """
    Create RSI indicator chart
    """
    fig = go.Figure()
    
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df['RSI'],
            name='RSI',
            line=dict(color='purple', width=2)
        )
    )
    
    # Add overbought/oversold lines
    fig.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought")
    fig.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold")
    fig.add_hline(y=50, line_dash="dot", line_color="gray")
    
    fig.update_layout(
        title='RSI (Relative Strength Index)',
        xaxis_title='Date',
        yaxis_title='RSI',
        height=300,
        yaxis_range=[0, 100]
    )
    
    return fig


def create_macd_chart(df):
    """
    Create MACD indicator chart
    """
    fig = go.Figure()
    
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df['MACD'],
            name='MACD',
            line=dict(color='blue', width=2)
        )
    )
    
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df['MACD_Signal'],
            name='Signal',
            line=dict(color='red', width=2)
        )
    )
    
    # Histogram
    colors = ['green' if val >= 0 else 'red' for val in df['MACD_Diff']]
    fig.add_trace(
        go.Bar(
            x=df.index,
            y=df['MACD_Diff'],
            name='Histogram',
            marker_color=colors
        )
    )
    
    fig.update_layout(
        title='MACD (Moving Average Convergence Divergence)',
        xaxis_title='Date',
        yaxis_title='MACD',
        height=300,
        hovermode='x unified'
    )
    
    return fig


def create_bollinger_bands_chart(df):
    """
    Create Bollinger Bands chart
    """
    fig = go.Figure()
    
    # Upper band
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df['BB_High'],
            name='Upper Band',
            line=dict(color='gray', width=1, dash='dash')
        )
    )
    
    # Middle band
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df['BB_Mid'],
            name='Middle Band',
            line=dict(color='blue', width=1)
        )
    )
    
    # Lower band
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df['BB_Low'],
            name='Lower Band',
            line=dict(color='gray', width=1, dash='dash'),
            fill='tonexty'
        )
    )
    
    # Price
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df['Close'],
            name='Close Price',
            line=dict(color='black', width=2)
        )
    )
    
    fig.update_layout(
        title='Bollinger Bands',
        xaxis_title='Date',
        yaxis_title='Price',
        height=400,
        hovermode='x unified'
    )
    
    return fig


def create_score_gauge(score, title="Overall Score"):
    """
    Create gauge chart for scores
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title},
        delta={'reference': 50},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 30], 'color': "lightcoral"},
                {'range': [30, 60], 'color': "lightyellow"},
                {'range': [60, 100], 'color': "lightgreen"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 70
            }
        }
    ))
    
    fig.update_layout(height=300)
    
    return fig


def create_comparison_radar(scores_dict):
    """
    Create radar chart comparing different score categories
    """
    categories = list(scores_dict.keys())
    values = list(scores_dict.values())
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Scores'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=False,
        title='Score Breakdown',
        height=400
    )
    
    return fig
