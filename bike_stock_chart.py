"""
Bike Sharing Stock Market Style Chart
This tool creates an interactive stock market-style visualization of bike rental counts over time.
It combines hourly data to show precise time series with accurate bike counts.
"""

import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

def load_and_prepare_data(hour_csv_path):
    """
    Load hourly bike sharing data and prepare it for visualization.
    
    Args:
        hour_csv_path: Path to the hour.csv file
        
    Returns:
        DataFrame with datetime index and bike counts
    """
    # Load hourly data
    hour_data = pd.read_csv(hour_csv_path)
    
    # Create a proper datetime column by combining date and hour
    hour_data['datetime'] = pd.to_datetime(hour_data['dteday']) + pd.to_timedelta(hour_data['hr'], unit='h')
    
    # Sort by datetime to ensure chronological order
    hour_data = hour_data.sort_values('datetime')
    
    # Select relevant columns
    chart_data = hour_data[['datetime', 'cnt', 'casual', 'registered', 'temp', 'weathersit']].copy()
    
    return chart_data


def create_stock_chart(
    data,
    title: str = "Bike Sharing - Stock Market Style Chart",
    smooth_window_hours: int = 6,
    initial_window_days: int = 30,
):
    """
    Create an interactive stock market-style chart using Plotly.
    Shows continuous line with hours on x-axis, just like real stock charts.
    
    Args:
        data: DataFrame with datetime and bike count data
        title: Chart title
        
    Returns:
        Plotly figure object
    """
    # Create figure
    fig = go.Figure()
    
    # Optionally smooth the hourly series with a centered rolling mean to create a wave-like line
    if smooth_window_hours and smooth_window_hours > 1:
        y_series = data['cnt'].rolling(smooth_window_hours, center=True, min_periods=1).mean()
        trace_name = f'Total Bikes (smoothed {smooth_window_hours}h)'
    else:
        y_series = data['cnt']
        trace_name = 'Total Bikes'

    # Add main line chart for total bike count (single smooth wave)
    fig.add_trace(go.Scatter(
        x=data['datetime'],
        y=y_series,
        mode='lines',
        name=trace_name,
        line=dict(color='#0071eb', width=1.8),
        line_shape='spline',    # Smooth curve between points
        hovertemplate='<b>%{x|%Y-%m-%d %H:00}</b><br>Bikes: %{y}<extra></extra>'
    ))
    
    # Compute initial x-axis window (last N days)
    x_end = data['datetime'].max()
    x_start = x_end - pd.Timedelta(days=initial_window_days)

    # Update layout to look exactly like stock charts / TradingView-like
    fig.update_layout(
        title=dict(
            text=title,
            font=dict(size=20, color='#1a1a1a', family='Arial, sans-serif'),
            x=0.05
        ),
        xaxis=dict(
            title='',
            showgrid=True,
            gridcolor='#f0f0f0',
            # TradingView style: pan/zoom only (hide bottom mini slider)
            rangeslider=dict(visible=False),
            type='date',
            # Show hours when zoomed in enough, dates otherwise
            tickformatstops=[
                # < 1 hour
                dict(dtickrange=[None, 1000 * 60 * 60], value='%H:%M\n%b %d'),
                # 1 hour .. < 1 day
                dict(dtickrange=[1000 * 60 * 60, 1000 * 60 * 60 * 24], value='%H:%M\n%b %d'),
                # 1 day .. < 1 month
                dict(dtickrange=[1000 * 60 * 60 * 24, 'M1'], value='%b %d, %Y'),
                # >= 1 month
                dict(dtickrange=['M1', None], value='%b %Y'),
            ],
            range=[x_start, x_end],
            showspikes=True,
            spikemode='across',
            spikesnap='cursor',
            spikecolor='#a0a0a0',
            spikethickness=1,
            showline=True,
            linewidth=1,
            linecolor='#e0e0e0'
        ),
        yaxis=dict(
            title='Bike Count',
            showgrid=True,
            gridcolor='#f0f0f0',
            rangemode='normal',
            automargin=True,
            showspikes=True,
            spikemode='across',
            spikesnap='cursor',
            spikecolor='#a0a0a0',
            spikethickness=1,
            showline=True,
            linewidth=1,
            linecolor='#e0e0e0',
            side='right'
        ),
        hovermode='x',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(family='Arial, sans-serif', size=11),
        margin=dict(l=20, r=60, t=60, b=20),
        height=700,
        dragmode='pan'
    )
    
    # Add range selector buttons (like stock charts)
    fig.update_xaxes(
        rangeselector=dict(
            buttons=list([
                dict(count=1, label="1D", step="day", stepmode="backward"),
                dict(count=7, label="1W", step="day", stepmode="backward"),
                dict(count=1, label="1M", step="month", stepmode="backward"),
                dict(count=3, label="3M", step="month", stepmode="backward"),
                dict(count=6, label="6M", step="month", stepmode="backward"),
                dict(count=1, label="1Y", step="year", stepmode="backward"),
                dict(step="all", label="ALL")
            ]),
            bgcolor='white',
            activecolor='#0071eb',
            bordercolor='#e0e0e0',
            borderwidth=1,
            x=0,
            y=1.05,
            xanchor='left',
            yanchor='top'
        )
    )
    
    return fig


def _plotly_tradingview_config():
    """Return Plotly config dict with TradingView-like controls."""
    return dict(
        responsive=True,
        displaylogo=False,
        scrollZoom=True,
        doubleClick='reset',
        toImageButtonOptions=dict(format='png', filename='bike_chart', scale=2),
        modeBarButtonsToAdd=[
            'drawline',
            'drawopenpath',
            'eraseshape',
        ],
        modeBarButtonsToRemove=[
            # keep zoom, pan, autoscale, reset; optionally remove non-trading tools
            'toggleSpikelines',
        ],
    )


def create_candlestick_chart(data, resample_period='D'):
    """
    Create a candlestick chart (OHLC) like real stock market charts.
    Each candle shows the first hour (Open), maximum (High), minimum (Low), 
    and last hour (Close) bike counts for each day.
    
    Args:
        data: DataFrame with datetime and bike count data
        resample_period: Resampling period ('D' for daily)
        
    Returns:
        Plotly figure object
    """
    # Resample hourly data to create daily OHLC (Open, High, Low, Close) format
    ohlc_data = data.set_index('datetime')['cnt'].resample(resample_period).agg({
        'open': 'first',   # First hour of the day
        'high': 'max',     # Maximum bikes in any hour that day
        'low': 'min',      # Minimum bikes in any hour that day
        'close': 'last'    # Last hour of the day
    }).dropna()
    
    # Create candlestick chart
    fig = go.Figure(data=[go.Candlestick(
        x=ohlc_data.index,
        open=ohlc_data['open'],
        high=ohlc_data['high'],
        low=ohlc_data['low'],
        close=ohlc_data['close'],
        name='Bike Count',
        increasing_line_color='#26A96C',
        decreasing_line_color='#FC440F',
        increasing_fillcolor='#26A96C',
        decreasing_fillcolor='#FC440F'
    )])
    
    # Update layout
    fig.update_layout(
        title=dict(
            text='Bike Sharing - Candlestick Chart (Daily OHLC from Hourly Data)',
            font=dict(size=20, color='#1a1a1a', family='Arial, sans-serif'),
            x=0.05
        ),
        xaxis=dict(
            title='',
            rangeslider=dict(visible=True, thickness=0.05),
            showgrid=True,
            gridcolor='#f0f0f0'
        ),
        yaxis=dict(
            title='Bike Count',
            showgrid=True,
            gridcolor='#f0f0f0',
            side='right'
        ),
        plot_bgcolor='white',
        paper_bgcolor='white',
        height=700,
        font=dict(family='Arial, sans-serif', size=11),
        margin=dict(l=20, r=60, t=60, b=20),
        dragmode='pan'
    )
    
    # Add range selector
    fig.update_xaxes(
        rangeselector=dict(
            buttons=list([
                dict(count=7, label="1W", step="day", stepmode="backward"),
                dict(count=1, label="1M", step="month", stepmode="backward"),
                dict(count=3, label="3M", step="month", stepmode="backward"),
                dict(count=6, label="6M", step="month", stepmode="backward"),
                dict(count=1, label="1Y", step="year", stepmode="backward"),
                dict(step="all", label="ALL")
            ]),
            bgcolor='white',
            activecolor='#0071eb',
            bordercolor='#e0e0e0',
            borderwidth=1,
            x=0,
            y=1.05,
            xanchor='left',
            yanchor='top'
        )
    )
    
    return fig


def main():
    """
    Main function to create and display bike sharing stock market charts.
    """
    # Path to the hourly data
    hour_csv_path = "/Users/alhlbx5/Documents/lvl3_MLops/bike+sharing+dataset/hour.csv"
    
    print("Loading bike sharing data...")
    data = load_and_prepare_data(hour_csv_path)
    
    print(f"Data loaded successfully!")
    print(f"Date range: {data['datetime'].min()} to {data['datetime'].max()}")
    print(f"Total records: {len(data)} hours")
    print(f"Total bikes rented: {data['cnt'].sum():,}")
    print(f"Average hourly rentals: {data['cnt'].mean():.2f}")
    print(f"Peak hour rentals: {data['cnt'].max()}")
    
    # Create line chart (stock market style - smooth wave)
    print("\nCreating stock market-style line chart...")
    line_chart = create_stock_chart(data, smooth_window_hours=6, initial_window_days=30)
    # Show with TradingView-like interactivity
    line_chart.show(config=_plotly_tradingview_config())
    
    # Save chart as HTML file
    print("\nSaving chart...")
    line_chart.write_html(
        "bike_stock_line_chart.html",
        include_plotlyjs='cdn',
        full_html=True,
        config=_plotly_tradingview_config(),
    )
    print("\n✅ Chart saved successfully!")
    print("   - bike_stock_line_chart.html (hourly continuous wave line)")
    print("\nYou can drag left/right to navigate, zoom in/out, and use the time range buttons!")
    print("Open the HTML file in your browser to see the interactive chart!")
    
    return data, line_chart


if __name__ == "__main__":
    data, line_chart = main()
