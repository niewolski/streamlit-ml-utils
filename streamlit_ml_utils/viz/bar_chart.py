# bar chart utilities

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from typing import Optional


def bar_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str = "Bar Chart",
    x_label: Optional[str] = None,
    y_label: Optional[str] = None,
    orientation: str = "v",
    height: int = 400,
    color: Optional[str] = None,
) -> None:
    # create an interactive bar chart
    # df: dataframe with data
    # x: column name for x-axis
    # y: column name for y-axis
    # title: chart title
    # x_label: x-axis label
    # y_label: y-axis label
    # orientation: bar orientation (v for vertical, h for horizontal)
    # height: chart height in pixels
    # color: column name for color mapping
    if orientation == "v":
        fig = go.Figure(data=[
            go.Bar(
                x=df[x],
                y=df[y],
                marker_color=df[color] if color else None,
                text=df[y],
                texttemplate='%{text:.2s}',
                textposition='outside',
                hovertemplate=f'<b>%{{x}}</b><br>{y}: %{{y}}<extra></extra>',
            )
        ])
        fig.update_layout(
            xaxis_title=x_label or x,
            yaxis_title=y_label or y,
        )
    else:
        fig = go.Figure(data=[
            go.Bar(
                x=df[y],
                y=df[x],
                orientation='h',
                marker_color=df[color] if color else None,
                text=df[y],
                texttemplate='%{text:.2s}',
                textposition='outside',
                hovertemplate=f'<b>%{{y}}</b><br>{y}: %{{x}}<extra></extra>',
            )
        ])
        fig.update_layout(
            xaxis_title=y_label or y,
            yaxis_title=x_label or x,
        )
    
    fig.update_layout(
        title=title,
        height=height,
        template='plotly_white',
        showlegend=False,
    )
    
    st.plotly_chart(fig, use_container_width=True)

