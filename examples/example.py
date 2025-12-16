# example streamlit app using streamlit-ml-utils
# run with: streamlit run examples/example.py

import streamlit as st
import pandas as pd
import numpy as np
from streamlit_ml_utils.ui import kpi_row, section_header, sidebar_filters
from streamlit_ml_utils.data import generate_fake_data, clean_dataframe, feature_engineering
from streamlit_ml_utils.ml import train_test_split, evaluate_model, baseline_models, feature_importance
from streamlit_ml_utils.viz import line_chart, bar_chart, forecast_plot, importance_plot
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(
    page_title="Streamlit ML Utils Demo",
    page_icon=None,
    layout="wide",
)

st.title("Streamlit ML Utils - Demo App")
st.markdown("This app demonstrates the capabilities of `streamlit-ml-utils` library.")

# sidebar
st.sidebar.header("Configuration")
n_rows = st.sidebar.slider("Number of rows", 100, 5000, 1000)
generate_new = st.sidebar.button("Generate New Data")

# generate or load data
if 'df' not in st.session_state or generate_new:
    with st.spinner("Generating synthetic data..."):
        df = generate_fake_data(
            n_rows=n_rows,
            include_dates=True,
            include_categorical=True,
            include_numerical=True,
        )
        st.session_state['df'] = df
        st.success(f"Generated {n_rows} rows of data")

df = st.session_state['df']

# tab 1: dashboard
tab1, tab2, tab3, tab4 = st.tabs(["Dashboard", "Data Processing", "ML Pipeline", "Visualizations"])

with tab1:
    section_header("KPI Dashboard", description="Key performance indicators")
    
    # calculate kpis
    total_value = df['value'].sum()
    avg_value = df['value'].mean()
    total_quantity = df['quantity'].sum()
    
    kpis = [
        {
            "title": "Total Value",
            "value": total_value,
            "delta": 5.2,
            "delta_label": "vs baseline",
            "format_func": lambda x: f"${x:,.0f}",
        },
        {
            "title": "Average Value",
            "value": avg_value,
            "delta": -2.1,
            "delta_label": "vs baseline",
            "format_func": lambda x: f"${x:.2f}",
        },
        {
            "title": "Total Quantity",
            "value": total_quantity,
            "delta": 1.8,
            "delta_label": "vs baseline",
        },
    ]
    
    kpi_row(kpis, columns=3)
    
    # data preview
    st.divider()
    section_header("Data Preview", description="First 100 rows")
    st.dataframe(df.head(100), use_container_width=True)

with tab2:
    section_header("Data Processing", description="Clean and engineer features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Original Data")
        st.write(f"Shape: {df.shape}")
        st.write(f"Missing values: {df.isnull().sum().sum()}")
        st.write(f"Duplicates: {df.duplicated().sum()}")
    
    # clean data
    if st.button("Clean Data"):
        df_cleaned = clean_dataframe(
            df,
            drop_duplicates=True,
            fill_na_strategy='mean',
            remove_outliers=True,
        )
        st.session_state['df_cleaned'] = df_cleaned
    
    if 'df_cleaned' in st.session_state:
        with col2:
            st.subheader("Cleaned Data")
            st.write(f"Shape: {st.session_state['df_cleaned'].shape}")
            st.write(f"Missing values: {st.session_state['df_cleaned'].isnull().sum().sum()}")
            st.write(f"Duplicates: {st.session_state['df_cleaned'].duplicated().sum()}")
    
    # feature engineering
    st.divider()
    if st.button("Engineer Features"):
        df_eng = feature_engineering(
            df,
            extract_date_features=True,
            encode_categorical=False,
        )
        st.session_state['df_eng'] = df_eng
        st.success(f"Engineered features. New shape: {df_eng.shape}")
        
        with st.expander("View engineered columns"):
            date_cols = [col for col in df_eng.columns if col.endswith(('_year', '_month', '_day', '_quarter'))]
            st.write(f"Date features: {', '.join(date_cols[:10])}")

with tab3:
    section_header("ML Pipeline", description="Train and evaluate models")
    
    # prepare data
    if 'df_eng' not in st.session_state:
        st.warning("Please engineer features first (Data Processing tab)")
    else:
        df_ml = st.session_state['df_eng']
        
        # select target
        numeric_cols = df_ml.select_dtypes(include=[np.number]).columns.tolist()
        target = st.selectbox("Select target variable", numeric_cols, index=0)
        
        # features
        feature_cols = [col for col in numeric_cols if col != target]
        X = df_ml[feature_cols]
        y = df_ml[target]
        
        # train/test split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        st.info(f"Train: {X_train.shape[0]} samples | Test: {X_test.shape[0]} samples")
        
        # train model
        if st.button("Train Random Forest"):
            with st.spinner("Training model..."):
                model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
                model.fit(X_train, y_train)
                
                y_pred = model.predict(X_test)
                
                st.session_state['model'] = model
                st.session_state['y_pred'] = y_pred
                st.session_state['y_test'] = y_test
        
        # evaluate
        if 'model' in st.session_state:
            st.divider()
            st.subheader("Model Evaluation")
            evaluate_model(st.session_state['y_test'], st.session_state['y_pred'], task_type="regression")
            
            # feature importance
            st.divider()
            st.subheader("Feature Importance")
            importance_df = feature_importance(
                st.session_state['model'],
                feature_names=feature_cols,
                top_n=15,
            )
            importance_plot(importance_df, top_n=15)
        
        # baseline models
        st.divider()
        if st.button("Compare Baseline Models"):
            baseline_models(
                X_train, y_train,
                X_test, y_test,
                task_type="regression",
            )

with tab4:
    section_header("Visualizations", description="Interactive charts and plots")
    
    # line chart
    st.subheader("Time Series")
    if 'date' in df.columns:
        df_time = df.groupby(df['date'].dt.date)['value'].sum().reset_index()
        line_chart(
            df_time,
            x='date',
            y='value',
            title="Daily Value Trend",
            y_label="Total Value",
        )
    
    # bar chart
    st.subheader("Category Analysis")
    if 'category' in df.columns:
        df_cat = df.groupby('category')['value'].mean().reset_index().sort_values('value', ascending=False)
        bar_chart(
            df_cat,
            x='category',
            y='value',
            title="Average Value by Category",
            y_label="Average Value",
        )
    
    # forecast plot
    st.subheader("Forecast Example")
    dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
    historical = 100 + np.random.randn(len(dates)).cumsum()
    
    forecast_dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
    forecast_values = historical[-1] + np.random.randn(30).cumsum()
    lower = forecast_values - 15
    upper = forecast_values + 15
    
    forecast_plot(
        months=list(dates) + list(forecast_dates),
        values=list(historical),
        forecast=list(forecast_values),
        confidence_interval=(list(lower), list(upper)),
        title="Example Forecast with Confidence Interval",
        x_label="Date",
        y_label="Value",
    )

st.sidebar.divider()
st.sidebar.markdown("**Built with [streamlit-ml-utils](https://github.com/niewolski/streamlit-ml-utils)**")
