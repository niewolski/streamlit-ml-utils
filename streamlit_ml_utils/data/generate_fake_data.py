# synthetic data generation utilities

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Optional


def generate_fake_data(
    n_rows: int = 1000,
    date_range: Optional[tuple] = None,
    include_categorical: bool = True,
    include_numerical: bool = True,
    include_dates: bool = True,
    seed: int = 42,
) -> pd.DataFrame:
    # generate synthetic dataset for testing and demos
    # n_rows: number of rows to generate
    # date_range: tuple with start_date and end_date
    # include_categorical: include categorical columns
    # include_numerical: include numerical columns
    # include_dates: include date column
    # seed: random seed for reproducibility
    # returns: generated synthetic dataset
    np.random.seed(seed)
    
    data = {}
    
    # date column
    if include_dates:
        if date_range:
            start_date, end_date = date_range
        else:
            start_date = datetime.now() - timedelta(days=365)
            end_date = datetime.now()
        
        dates = pd.date_range(start_date, end_date, periods=n_rows)
        data['date'] = dates
    
    # numerical columns
    if include_numerical:
        data['value'] = np.random.normal(100, 20, n_rows)
        data['quantity'] = np.random.poisson(10, n_rows)
        data['price'] = np.random.uniform(10, 100, n_rows)
        data['score'] = np.random.uniform(0, 100, n_rows)
    
    # categorical columns
    if include_categorical:
        categories = ['A', 'B', 'C', 'D', 'E']
        regions = ['North', 'South', 'East', 'West', 'Central']
        statuses = ['Active', 'Inactive', 'Pending']
        
        data['category'] = np.random.choice(categories, n_rows)
        data['region'] = np.random.choice(regions, n_rows)
        data['status'] = np.random.choice(statuses, n_rows)
    
    df = pd.DataFrame(data)
    
    # add some correlation between numerical and categorical
    if include_numerical and include_categorical:
        category_map = {'A': 10, 'B': 5, 'C': 0, 'D': -5, 'E': -10}
        df['value'] = df['value'] + df['category'].map(category_map).fillna(0)
    
    return df

