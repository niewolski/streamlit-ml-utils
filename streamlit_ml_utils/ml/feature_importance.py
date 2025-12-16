# feature importance utilities

import streamlit as st
import pandas as pd
import numpy as np
from typing import Optional, List
import matplotlib.pyplot as plt
import seaborn as sns


def feature_importance(
    model,
    feature_names: Optional[List[str]] = None,
    top_n: int = 20,
    show_plot: bool = True,
) -> pd.DataFrame:
    # extract and display feature importance
    # model: trained model with feature_importances_ or coef_ attribute
    # feature_names: names of features
    # top_n: number of top features to show
    # show_plot: display importance plot
    # returns: dataframe with feature importance
    
    # get feature names
    if feature_names is None:
        if hasattr(model, 'feature_names_in_'):
            feature_names = model.feature_names_in_
        elif hasattr(model, 'feature_importances_'):
            n_features = len(model.feature_importances_)
            feature_names = [f'feature_{i}' for i in range(n_features)]
        else:
            raise ValueError("cannot determine feature names. please provide feature_names parameter.")
    
    # get importance values
    if hasattr(model, 'feature_importances_'):
        importances = model.feature_importances_
    elif hasattr(model, 'coef_'):
        importances = np.abs(model.coef_)
        if importances.ndim > 1:
            importances = importances.mean(axis=0)
    else:
        raise ValueError("model does not have feature_importances_ or coef_ attribute")
    
    # create dataframe
    importance_df = pd.DataFrame({
        'feature': feature_names,
        'importance': importances,
    }).sort_values('importance', ascending=False).head(top_n)
    
    # display plot
    if show_plot:
        height = max(6, top_n * 0.3)
        fig, ax = plt.subplots(figsize=(10, height))
        sns.barplot(data=importance_df, y='feature', x='importance', ax=ax, palette='viridis')
        ax.set_xlabel('importance')
        ax.set_ylabel('feature')
        ax.set_title(f'top {top_n} feature importance')
        plt.tight_layout()
        st.pyplot(fig)
    
    return importance_df

