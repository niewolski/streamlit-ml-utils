# train-test split utilities

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split as sk_train_test_split
from typing import Optional, Tuple, Union


def train_test_split(
    X: Union[pd.DataFrame, np.ndarray],
    y: Optional[Union[pd.Series, np.ndarray]] = None,
    test_size: float = 0.2,
    random_state: int = 42,
    stratify: Optional[np.ndarray] = None,
) -> Tuple:
    # split data into train and test sets
    # X: features
    # y: target variable
    # test_size: proportion of test set
    # random_state: random seed
    # stratify: array for stratified splitting
    # returns: tuple with train and test splits
    if y is not None:
        return sk_train_test_split(
            X, y,
            test_size=test_size,
            random_state=random_state,
            stratify=stratify,
        )
    else:
        return sk_train_test_split(
            X,
            test_size=test_size,
            random_state=random_state,
        )

