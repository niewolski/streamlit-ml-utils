# feature importance plotting utilities

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from typing import Optional


def importance_plot(
    importance_df: pd.DataFrame,
    feature_col: str = "feature",
    importance_col: str = "importance",
    title: str = "Feature Importance",
    top_n: int = 20,
    height: int = 500,
) -> None:
    # create interactive feature importance plot
    # importance_df: dataframe with feature importance
    # feature_col: column name for features
    # importance_col: column name for importance values
    # title: plot title
    # top_n: number of top features to show
    # height: plot height in pixels
    
    # sort and get top n
    df_sorted = importance_df.sort_values(importance_col, ascending=True).tail(top_n)
    
    fig = go.Figure(data=[
        go.Bar(
            x=df_sorted[importance_col],
            y=df_sorted[feature_col],
            orientation='h',
            marker=dict(
                color=df_sorted[importance_col],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="importance"),
            ),
            text=df_sorted[importance_col].round(4),
            texttemplate='%{text:.4f}',
            textposition='outside',
            hovertemplate='<b>%{y}</b><br>importance: %{x:.4f}<extra></extra>',
        )
    ])
    
    fig.update_layout(
        title=title,
        xaxis_title="importance",
        yaxis_title="feature",
        height=height,
        template='plotly_white',
        showlegend=False,
    )
    
    st.plotly_chart(fig, use_container_width=True)

