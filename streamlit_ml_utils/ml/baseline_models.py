# baseline model utilities

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.dummy import DummyRegressor, DummyClassifier
from typing import Literal, Union


def baseline_models(
    X_train: Union[pd.DataFrame, np.ndarray],
    y_train: Union[pd.Series, np.ndarray],
    X_test: Union[pd.DataFrame, np.ndarray],
    y_test: Union[pd.Series, np.ndarray],
    task_type: Literal["regression", "classification"] = "regression",
    include_mean: bool = True,
    include_linear: bool = True,
    include_rf: bool = True,
) -> dict:
    # train and evaluate baseline models
    # X_train: training features
    # y_train: training target
    # X_test: test features
    # y_test: test target
    # task_type: task type (regression or classification)
    # include_mean: include mean/median baseline
    # include_linear: include linear model
    # include_rf: include random forest
    # returns: dictionary with model names and predictions
    results = {}
    
    if task_type == "regression":
        # mean baseline
        if include_mean:
            mean_model = DummyRegressor(strategy='mean')
            mean_model.fit(X_train, y_train)
            results['mean baseline'] = mean_model.predict(X_test)
        
        # linear regression
        if include_linear:
            linear_model = LinearRegression()
            linear_model.fit(X_train, y_train)
            results['linear regression'] = linear_model.predict(X_test)
        
        # random forest
        if include_rf:
            rf_model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
            rf_model.fit(X_train, y_train)
            results['random forest'] = rf_model.predict(X_test)
    
    elif task_type == "classification":
        # most frequent baseline
        if include_mean:
            dummy_model = DummyClassifier(strategy='most_frequent')
            dummy_model.fit(X_train, y_train)
            results['most frequent baseline'] = dummy_model.predict(X_test)
        
        # logistic regression
        if include_linear:
            log_model = LogisticRegression(random_state=42, max_iter=1000, n_jobs=-1)
            log_model.fit(X_train, y_train)
            results['logistic regression'] = log_model.predict(X_test)
        
        # random forest
        if include_rf:
            rf_model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
            rf_model.fit(X_train, y_train)
            results['random forest'] = rf_model.predict(X_test)
    
    # display results
    st.subheader("baseline models comparison")
    
    from .evaluate import evaluate_model
    
    for model_name, y_pred in results.items():
        with st.expander(model_name):
            evaluate_model(y_test, y_pred, task_type=task_type, show_plot=False)
    
    return results

