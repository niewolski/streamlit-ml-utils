# standardized sidebar filters for streamlit apps

import streamlit as st
from datetime import datetime, date
from typing import Any, Optional, Dict, List


def sidebar_filters(
    date_range: bool = True,
    date_column: Optional[str] = None,
    df: Any = None,
    selectors: Optional[Dict[str, list]] = None,
    file_upload: bool = False,
    file_types: Optional[List[str]] = None,
) -> Dict[str, Any]:
    # create standardized sidebar with filters
    # date_range: show date range picker
    # date_column: column name for date filtering
    # df: dataframe to extract date range from
    # selectors: dictionary of label and options for selectboxes
    # file_upload: show file uploader
    # file_types: allowed file types
    # returns: dictionary with filter values
    filters = {}
    
    with st.sidebar:
        st.header("Filters")
        
        # date range picker
        if date_range:
            if df is not None and date_column is not None:
                min_date = df[date_column].min().date() if hasattr(df[date_column].min(), 'date') else df[date_column].min()
                max_date = df[date_column].max().date() if hasattr(df[date_column].max(), 'date') else df[date_column].max()
            else:
                min_date = date(2020, 1, 1)
                max_date = date.today()
            
            date_range_selection = st.date_input(
                "Date Range",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date,
            )
            
            if len(date_range_selection) == 2:
                filters['start_date'] = date_range_selection[0]
                filters['end_date'] = date_range_selection[1]
            else:
                filters['start_date'] = min_date
                filters['end_date'] = max_date
        
        # selectors
        if selectors:
            st.divider()
            for label, options in selectors.items():
                key_name = label.lower().replace(' ', '_')
                filters[key_name] = st.selectbox(
                    label,
                    options=options,
                    key=f"filter_{label}",
                )
        
        # file upload
        if file_upload:
            st.divider()
            if file_types is None:
                file_types = ['csv']
            uploaded_file = st.file_uploader(
                "Upload File",
                type=file_types,
            )
            filters['uploaded_file'] = uploaded_file
    
    return filters

