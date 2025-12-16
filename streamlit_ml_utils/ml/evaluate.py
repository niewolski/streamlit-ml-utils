# model evaluation utilities

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    r2_score,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)
from typing import Optional, Union


def evaluate_model(
    y_true: Union[np.ndarray, pd.Series],
    y_pred: Union[np.ndarray, pd.Series],
    task_type: str = "regression",
    show_plot: bool = True,
) -> dict:
    # evaluate model performance
    # y_true: true target values
    # y_pred: predicted target values
    # task_type: task type (regression or classification)
    # show_plot: display evaluation plots
    # returns: dictionary with evaluation metrics
    metrics = {}
    
    if task_type == "regression":
        metrics['MSE'] = mean_squared_error(y_true, y_pred)
        metrics['RMSE'] = np.sqrt(metrics['MSE'])
        metrics['MAE'] = mean_absolute_error(y_true, y_pred)
        metrics['R2'] = r2_score(y_true, y_pred)
        
        # display metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("MSE", f"{metrics['MSE']:.4f}")
        with col2:
            st.metric("RMSE", f"{metrics['RMSE']:.4f}")
        with col3:
            st.metric("MAE", f"{metrics['MAE']:.4f}")
        with col4:
            st.metric("R2", f"{metrics['R2']:.4f}")
        
        # plot
        if show_plot:
            import matplotlib.pyplot as plt
            
            fig, axes = plt.subplots(1, 2, figsize=(12, 5))
            
            # actual vs predicted
            axes[0].scatter(y_true, y_pred, alpha=0.5)
            min_val = y_true.min()
            max_val = y_true.max()
            axes[0].plot([min_val, max_val], [min_val, max_val], 'r--', lw=2)
            axes[0].set_xlabel('actual')
            axes[0].set_ylabel('predicted')
            axes[0].set_title('actual vs predicted')
            axes[0].grid(True, alpha=0.3)
            
            # residuals
            residuals = y_true - y_pred
            axes[1].scatter(y_pred, residuals, alpha=0.5)
            axes[1].axhline(y=0, color='r', linestyle='--', lw=2)
            axes[1].set_xlabel('predicted')
            axes[1].set_ylabel('residuals')
            axes[1].set_title('residual plot')
            axes[1].grid(True, alpha=0.3)
            
            plt.tight_layout()
            st.pyplot(fig)
    
    elif task_type == "classification":
        metrics['Accuracy'] = accuracy_score(y_true, y_pred)
        metrics['Precision'] = precision_score(y_true, y_pred, average='weighted', zero_division=0)
        metrics['Recall'] = recall_score(y_true, y_pred, average='weighted', zero_division=0)
        metrics['F1'] = f1_score(y_true, y_pred, average='weighted', zero_division=0)
        
        # display metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Accuracy", f"{metrics['Accuracy']:.4f}")
        with col2:
            st.metric("Precision", f"{metrics['Precision']:.4f}")
        with col3:
            st.metric("Recall", f"{metrics['Recall']:.4f}")
        with col4:
            st.metric("F1 Score", f"{metrics['F1']:.4f}")
        
        # confusion matrix
        if show_plot:
            cm = confusion_matrix(y_true, y_pred)
            
            import matplotlib.pyplot as plt
            import seaborn as sns
            
            fig, ax = plt.subplots(figsize=(8, 6))
            sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax)
            ax.set_xlabel('predicted')
            ax.set_ylabel('actual')
            ax.set_title('confusion matrix')
            st.pyplot(fig)
    
    return metrics


def evaluation_report(
    y_true: Union[np.ndarray, pd.Series],
    y_pred: Union[np.ndarray, pd.Series],
    task_type: str = "regression",
) -> pd.DataFrame:
    # generate evaluation report as dataframe
    # y_true: true target values
    # y_pred: predicted target values
    # task_type: task type (regression or classification)
    # returns: evaluation metrics as dataframe
    metrics = evaluate_model(y_true, y_pred, task_type=task_type, show_plot=False)
    return pd.DataFrame([metrics]).T.rename(columns={0: 'Value'})

