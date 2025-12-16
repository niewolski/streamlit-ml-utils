# dataframe cleaning utilities

import pandas as pd
import numpy as np
import streamlit as st
from typing import Optional, List


def clean_dataframe(
    df: pd.DataFrame,
    drop_na: bool = False,
    drop_duplicates: bool = False,
    fill_na_strategy: Optional[str] = None,
    fill_na_value: Optional[float] = None,
    remove_outliers: bool = False,
    outlier_method: str = "iqr",
    show_summary: bool = True,
) -> pd.DataFrame:
    # clean dataframe with various options
    # df: dataframe to clean
    # drop_na: drop rows with any nan values
    # drop_duplicates: drop duplicate rows
    # fill_na_strategy: strategy for filling nan (mean, median, mode, forward, backward)
    # fill_na_value: value to fill nan with
    # remove_outliers: remove outliers from numerical columns
    # outlier_method: method for outlier detection (iqr or zscore)
    # show_summary: display cleaning summary
    # returns: cleaned dataframe
    original_shape = df.shape
    df_cleaned = df.copy()
    
    # drop duplicates
    if drop_duplicates:
        before = len(df_cleaned)
        df_cleaned = df_cleaned.drop_duplicates()
        if show_summary:
            st.info(f"removed {before - len(df_cleaned)} duplicate rows")
    
    # handle nan values
    if drop_na:
        before = len(df_cleaned)
        df_cleaned = df_cleaned.dropna()
        if show_summary:
            st.info(f"removed {before - len(df_cleaned)} rows with nan")
    elif fill_na_strategy or fill_na_value is not None:
        numeric_cols = df_cleaned.select_dtypes(include=[np.number]).columns
        
        if fill_na_value is not None:
            df_cleaned[numeric_cols] = df_cleaned[numeric_cols].fillna(fill_na_value)
        elif fill_na_strategy == 'mean':
            df_cleaned[numeric_cols] = df_cleaned[numeric_cols].fillna(df_cleaned[numeric_cols].mean())
        elif fill_na_strategy == 'median':
            df_cleaned[numeric_cols] = df_cleaned[numeric_cols].fillna(df_cleaned[numeric_cols].median())
        elif fill_na_strategy == 'mode':
            for col in numeric_cols:
                mode_val = df_cleaned[col].mode()
                if len(mode_val) > 0:
                    df_cleaned[col] = df_cleaned[col].fillna(mode_val[0])
        elif fill_na_strategy == 'forward':
            df_cleaned = df_cleaned.ffill()
        elif fill_na_strategy == 'backward':
            df_cleaned = df_cleaned.bfill()
        
        if show_summary:
            strategy_text = fill_na_strategy or 'custom value'
            st.info(f"filled nan values using strategy: {strategy_text}")
    
    # remove outliers
    if remove_outliers:
        numeric_cols = df_cleaned.select_dtypes(include=[np.number]).columns
        before = len(df_cleaned)
        
        if outlier_method == 'iqr':
            for col in numeric_cols:
                q1 = df_cleaned[col].quantile(0.25)
                q3 = df_cleaned[col].quantile(0.75)
                iqr = q3 - q1
                lower_bound = q1 - 1.5 * iqr
                upper_bound = q3 + 1.5 * iqr
                mask = (df_cleaned[col] >= lower_bound) & (df_cleaned[col] <= upper_bound)
                df_cleaned = df_cleaned[mask]
        elif outlier_method == 'zscore':
            from scipy import stats
            z_scores = np.abs(stats.zscore(df_cleaned[numeric_cols]))
            mask = (z_scores < 3).all(axis=1)
            df_cleaned = df_cleaned[mask]
        
        if show_summary:
            st.info(f"removed {before - len(df_cleaned)} outlier rows")
    
    # summary
    if show_summary:
        st.success(f"cleaned: {original_shape[0]} -> {df_cleaned.shape[0]} rows, {original_shape[1]} -> {df_cleaned.shape[1]} columns")
    
    return df_cleaned

