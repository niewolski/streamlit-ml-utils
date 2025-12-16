# line chart utilities

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from typing import Optional, Union, List


def line_chart(
    df: pd.DataFrame,
    x: str,
    y: Union[str, List[str]],
    title: str = "Line Chart",
    x_label: Optional[str] = None,
    y_label: Optional[str] = None,
    height: int = 400,
) -> None:
    # create an interactive line chart
    # df: dataframe with data
    # x: column name for x-axis
    # y: column name(s) for y-axis
    # title: chart title
    # x_label: x-axis label
    # y_label: y-axis label
    # height: chart height in pixels
    fig = go.Figure()
    
    if isinstance(y, str):
        y = [y]
    
    for col in y:
        fig.add_trace(go.Scatter(
            x=df[x],
            y=df[col],
            mode='lines+markers',
            name=col,
            hovertemplate=f'<b>{col}</b><br>{x}: %{{x}}<br>Value: %{{y}}<extra></extra>',
        ))
    
    fig.update_layout(
        title=title,
        xaxis_title=x_label or x,
        yaxis_title=y_label or (y[0] if len(y) == 1 else "Value"),
        height=height,
        hovermode='x unified',
        template='plotly_white',
    )
    
    st.plotly_chart(fig, use_container_width=True)

