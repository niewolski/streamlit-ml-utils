# forecast plotting utilities

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from typing import Optional, Union, List


def forecast_plot(
    months: Union[List, pd.Series, np.ndarray],
    values: Union[List, pd.Series, np.ndarray],
    forecast: Optional[Union[List, pd.Series, np.ndarray]] = None,
    confidence_interval: Optional[tuple] = None,
    title: str = "Forecast",
    x_label: str = "Time",
    y_label: str = "Value",
    height: int = 500,
) -> None:
    # plot forecast with optional confidence intervals
    # months: time periods (x-axis)
    # values: historical values
    # forecast: forecasted values
    # confidence_interval: tuple with lower_bound and upper_bound
    # title: plot title
    # x_label: x-axis label
    # y_label: y-axis label
    # height: plot height in pixels
    fig = go.Figure()
    
    # historical data
    fig.add_trace(go.Scatter(
        x=months,
        y=values,
        mode='lines+markers',
        name='historical',
        line=dict(color='#1f77b4', width=2),
        marker=dict(size=6),
    ))
    
    # forecast
    if forecast is not None:
        # determine split point
        split_idx = len(values)
        if len(months) > split_idx:
            forecast_months = months[split_idx:]
        else:
            forecast_months = months
        
        fig.add_trace(go.Scatter(
            x=forecast_months,
            y=forecast,
            mode='lines+markers',
            name='forecast',
            line=dict(color='#ff7f0e', width=2, dash='dash'),
            marker=dict(size=6),
        ))
        
        # confidence interval
        if confidence_interval is not None:
            lower, upper = confidence_interval
            fig.add_trace(go.Scatter(
                x=forecast_months,
                y=upper,
                mode='lines',
                name='upper ci',
                line=dict(width=0),
                showlegend=False,
            ))
            fig.add_trace(go.Scatter(
                x=forecast_months,
                y=lower,
                mode='lines',
                name='lower ci',
                line=dict(width=0),
                fillcolor='rgba(255, 127, 14, 0.2)',
                fill='tonexty',
                showlegend=True,
            ))
    
    fig.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        height=height,
        hovermode='x unified',
        template='plotly_white',
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
        ),
    )
    
    st.plotly_chart(fig, use_container_width=True)

