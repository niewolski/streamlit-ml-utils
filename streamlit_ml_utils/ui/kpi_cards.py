# kpi card components with delta indicators

import streamlit as st
from typing import Union, Optional, Callable


def kpi_card(
    title: str,
    value: Union[float, int, str],
    delta: Optional[float] = None,
    delta_label: Optional[str] = None,
    help_text: Optional[str] = None,
    format_func: Optional[Callable] = None,
) -> None:
    # display a kpi card with optional delta indicator
    # title: kpi title
    # value: main kpi value
    # delta: change value (positive = increase, negative = decrease)
    # delta_label: custom label for delta
    # help_text: tooltip help text
    # format_func: custom formatting function for value
    # format the value
    if format_func:
        formatted_value = format_func(value)
    elif isinstance(value, float):
        formatted_value = f"{value:,.2f}"
    elif isinstance(value, int):
        formatted_value = f"{value:,}"
    else:
        formatted_value = str(value)

    # create columns for layout
    col1, col2 = st.columns([3, 1])
    
    # show metric in first column
    with col1:
        delta_color = "normal"
        if delta is not None:
            if delta < 0:
                delta_color = "inverse"
        
        st.metric(
            label=title,
            value=formatted_value,
            delta=f"{delta:+.1f}" if delta is not None else None,
            delta_color=delta_color,
            help=help_text,
        )
    
    # show delta label in second column
    if delta_label and delta is not None:
        with col2:
            st.caption(delta_label)


def kpi_row(
    kpis: list[dict],
    columns: int = 3,
) -> None:
    # display multiple kpi cards in a row
    # kpis: list of dictionaries with kpi data
    # columns: number of columns in the row
    cols = st.columns(columns)
    
    for idx, kpi in enumerate(kpis):
        with cols[idx % columns]:
            kpi_card(
                title=kpi.get("title", ""),
                value=kpi.get("value", 0),
                delta=kpi.get("delta"),
                delta_label=kpi.get("delta_label"),
                help_text=kpi.get("help_text"),
                format_func=kpi.get("format_func"),
            )

