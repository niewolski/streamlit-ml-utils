# layout utilities for streamlit dashboards

import streamlit as st
from typing import Callable, Any, Optional


def grid_layout(
    items: list[Any],
    columns: int = 2,
    item_func: Optional[Callable] = None,
) -> None:
    # display items in a grid layout
    # items: list of items to display
    # columns: number of columns
    # item_func: function to render each item
    cols = st.columns(columns)
    
    for idx, item in enumerate(items):
        col_idx = idx % columns
        with cols[col_idx]:
            if item_func:
                item_func(item)
            else:
                st.write(item)

