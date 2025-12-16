# feature engineering utilities for dates and categoricals

import pandas as pd
import numpy as np
from typing import List, Optional


def feature_engineering(
    df: pd.DataFrame,
    date_columns: Optional[List[str]] = None,
    categorical_columns: Optional[List[str]] = None,
    extract_date_features: bool = True,
    encode_categorical: bool = False,
    encoding_method: str = "onehot",
) -> pd.DataFrame:
    # perform feature engineering on dataframe
    # df: input dataframe
    # date_columns: date columns to process (auto-detected if none)
    # categorical_columns: categorical columns to encode (auto-detected if none)
    # extract_date_features: extract date features (day, month, quarter, etc)
    # encode_categorical: encode categorical variables
    # encoding_method: encoding method (onehot or label)
    # returns: dataframe with engineered features
    df_eng = df.copy()
    
    # auto-detect date columns
    if date_columns is None:
        potential_dates = df_eng.select_dtypes(include=['datetime64', 'object']).columns.tolist()
        date_columns = []
        for col in potential_dates:
            try:
                test_parse = pd.to_datetime(df_eng[col], errors='coerce')
                if test_parse.notna().any():
                    date_columns.append(col)
            except:
                pass
    
    # extract date features
    if extract_date_features:
        for col in date_columns:
            try:
                date_series = pd.to_datetime(df_eng[col])
                
                df_eng[f'{col}_year'] = date_series.dt.year
                df_eng[f'{col}_month'] = date_series.dt.month
                df_eng[f'{col}_day'] = date_series.dt.day
                df_eng[f'{col}_dayofweek'] = date_series.dt.dayofweek
                df_eng[f'{col}_quarter'] = date_series.dt.quarter
                df_eng[f'{col}_is_weekend'] = (date_series.dt.dayofweek >= 5).astype(int)
                
                # time-based features if time component exists
                if date_series.dt.hour.nunique() > 1:
                    df_eng[f'{col}_hour'] = date_series.dt.hour
                    is_business = (date_series.dt.hour >= 9) & (date_series.dt.hour < 17)
                    df_eng[f'{col}_is_business_hours'] = is_business.astype(int)
            except:
                pass
    
    # encode categorical variables
    if encode_categorical:
        if categorical_columns is None:
            categorical_columns = df_eng.select_dtypes(include=['object', 'category']).columns.tolist()
        
        for col in categorical_columns:
            if encoding_method == 'onehot':
                # one-hot encoding
                dummies = pd.get_dummies(df_eng[col], prefix=col, drop_first=True)
                df_eng = pd.concat([df_eng, dummies], axis=1)
                df_eng = df_eng.drop(columns=[col])
            elif encoding_method == 'label':
                # label encoding
                from sklearn.preprocessing import LabelEncoder
                le = LabelEncoder()
                df_eng[f'{col}_encoded'] = le.fit_transform(df_eng[col].astype(str))
                df_eng = df_eng.drop(columns=[col])
    
    return df_eng

