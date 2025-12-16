# csv loading and validation utilities

import streamlit as st
import pandas as pd
from typing import Optional


def load_csv(
    file,
    encoding: str = "utf-8",
    sep: str = ",",
    validate: bool = True,
    show_info: bool = True,
) -> Optional[pd.DataFrame]:
    # load and validate csv file
    # file: csv file to load
    # encoding: file encoding
    # sep: csv separator
    # validate: perform basic validation
    # show_info: display file info in streamlit
    # returns: loaded dataframe or none if loading fails
    try:
        # read csv file
        df = pd.read_csv(file, encoding=encoding, sep=sep)
        
        # validation
        if validate:
            if df.empty:
                st.error("csv file is empty")
                return None
            
            if df.shape[0] == 0:
                st.warning("csv file has no rows")
            
            # check for duplicate columns
            if df.columns.duplicated().any():
                st.warning("csv has duplicate column names")
        
        # display info
        if show_info:
            st.success(f"loaded {df.shape[0]:,} rows x {df.shape[1]} columns")
            with st.expander("data preview"):
                st.dataframe(df.head(), use_container_width=True)
                col_list = df.columns.tolist()[:10]
                st.caption(f"columns: {', '.join(col_list)}")
                if len(df.columns) > 10:
                    st.caption(f"... and {len(df.columns) - 10} more")
        
        return df
    
    except pd.errors.EmptyDataError:
        st.error("csv file is empty or invalid")
        return None
    except Exception as e:
        st.error(f"error loading csv: {str(e)}")
        return None

