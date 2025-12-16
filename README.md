# Streamlit ML Utils

A collection of reusable helper functions for building data-driven Streamlit applications and ML dashboards.

## Why this repo exists

Built from real-world experience creating internal AI tools and dashboards. This library focuses on clean, reusable, and production-friendly utilities that eliminate repetitive code in Streamlit ML projects.

Perfect for:
- Rapid prototyping of ML dashboards
- Building internal data science tools
- Creating portfolio projects
- Standardizing ML workflows in Streamlit

## Installation

```bash
pip install streamlit-ml-utils
```

Or install from source:

```bash
git clone https://github.com/niewolski/streamlit-ml-utils.git
cd streamlit-ml-utils
pip install -e .
```

## Modules

### UI Components (streamlit_ml_utils.ui)

Reusable Streamlit UI components for consistent dashboards.

- `kpi_card()` - KPI cards with delta indicators
- `kpi_row()` - Display multiple KPIs in a grid
- `sidebar_filters()` - Standardized sidebar with date range, selectors, and file upload
- `section_header()` - Enhanced section headers with icons
- `grid_layout()` - Grid layout helper for dashboards

### Data Utilities (streamlit_ml_utils.data)

Data loading, cleaning, and preprocessing helpers.

- `load_csv()` - Load and validate CSV files with error handling
- `generate_fake_data()` - Generate synthetic datasets for demos and testing
- `clean_dataframe()` - Clean DataFrames (handle NaN, duplicates, outliers)
- `feature_engineering()` - Extract date features and encode categoricals

### ML Utilities (streamlit_ml_utils.ml)

Model training, evaluation, and baseline utilities.

- `train_test_split()` - Wrapper for sklearn train/test split
- `evaluate_model()` - Comprehensive model evaluation with metrics and plots
- `evaluation_report()` - Generate evaluation reports as DataFrames
- `feature_importance()` - Extract and visualize feature importance
- `baseline_models()` - Quick baseline models (mean, linear, RF)

### Visualization (streamlit_ml_utils.viz)

Plotting helpers for ML outputs.

- `line_chart()` - Interactive line charts with Plotly
- `bar_chart()` - Interactive bar charts
- `forecast_plot()` - Forecast plots with confidence intervals
- `importance_plot()` - Feature importance visualizations

## Quick Start

### Example 1: KPI Dashboard

```python
import streamlit as st
from streamlit_ml_utils.ui import kpi_row, section_header

st.set_page_config(page_title="Dashboard", layout="wide")

section_header("Sales Dashboard", description="Monthly performance overview")

kpis = [
    {"title": "Total Revenue", "value": 125000, "delta": 5.2, "delta_label": "vs last month"},
    {"title": "Orders", "value": 3420, "delta": -2.1, "delta_label": "vs last month"},
    {"title": "Avg Order Value", "value": 36.5, "delta": 1.8, "delta_label": "vs last month"},
]

kpi_row(kpis, columns=3)
```

### Example 2: Data Loading & Cleaning

```python
import streamlit as st
from streamlit_ml_utils.data import load_csv, clean_dataframe, generate_fake_data
from streamlit_ml_utils.ui import sidebar_filters

# Generate or load data
if st.button("Generate Sample Data"):
    df = generate_fake_data(n_rows=1000, include_dates=True)
    st.session_state['df'] = df

# Sidebar filters
filters = sidebar_filters(
    date_range=True,
    selectors={"Category": ["A", "B", "C", "D", "E"]},
    file_upload=True,
    file_types=['csv']
)

# Load CSV if uploaded
if filters.get('uploaded_file'):
    df = load_csv(filters['uploaded_file'])
    if df is not None:
        st.session_state['df'] = df

# Clean data
if 'df' in st.session_state:
    df_cleaned = clean_dataframe(
        st.session_state['df'],
        drop_duplicates=True,
        fill_na_strategy='mean',
        remove_outliers=True,
    )
```

### Example 3: ML Pipeline

```python
import streamlit as st
from streamlit_ml_utils.data import generate_fake_data, feature_engineering
from streamlit_ml_utils.ml import train_test_split, evaluate_model, baseline_models
from streamlit_ml_utils.viz import importance_plot
from sklearn.ensemble import RandomForestRegressor

# Generate data
df = generate_fake_data(n_rows=1000)

# Feature engineering
df = feature_engineering(df, extract_date_features=True)

# Prepare data
X = df.drop(columns=['value'])
y = df['value']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
evaluate_model(y_test, y_pred, task_type="regression")

# Feature importance
from streamlit_ml_utils.ml import feature_importance
importance_df = feature_importance(model, feature_names=X.columns.tolist())
importance_plot(importance_df)
```

### Example 4: Forecast Visualization

```python
import streamlit as st
import pandas as pd
import numpy as np
from streamlit_ml_utils.viz import forecast_plot

# Historical data
dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
values = 100 + np.random.randn(len(dates)).cumsum()

# Forecast (next 30 days)
forecast_dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
forecast_values = values[-1] + np.random.randn(30).cumsum()

# Confidence interval
lower = forecast_values - 10
upper = forecast_values + 10

forecast_plot(
    months=list(dates) + list(forecast_dates),
    values=list(values),
    forecast=list(forecast_values),
    confidence_interval=(list(lower), list(upper)),
    title="Sales Forecast",
)
```

## API Reference

### UI Components

#### `kpi_card(title, value, delta=None, delta_label=None, help_text=None, format_func=None)`
Display a KPI card with optional delta indicator.

#### `kpi_row(kpis, columns=3)`
Display multiple KPI cards in a row.

#### `sidebar_filters(date_range=True, date_column=None, df=None, selectors=None, file_upload=False, file_types=None)`
Create standardized sidebar with filters. Returns dictionary with filter values.

#### `section_header(title, icon=None, description=None, divider=True)`
Display a styled section header.

### Data Utilities

#### `load_csv(file, encoding="utf-8", sep=",", validate=True, show_info=True)`
Load and validate CSV file. Returns DataFrame or None.

#### `generate_fake_data(n_rows=1000, date_range=None, include_categorical=True, include_numerical=True, include_dates=True, seed=42)`
Generate synthetic dataset for testing and demos.

#### `clean_dataframe(df, drop_na=False, drop_duplicates=False, fill_na_strategy=None, fill_na_value=None, remove_outliers=False, outlier_method="iqr", show_summary=True)`
Clean DataFrame with various options.

#### `feature_engineering(df, date_columns=None, categorical_columns=None, extract_date_features=True, encode_categorical=False, encoding_method="onehot")`
Perform feature engineering on DataFrame.

### ML Utilities

#### `train_test_split(X, y=None, test_size=0.2, random_state=42, stratify=None)`
Split data into train and test sets.

#### `evaluate_model(y_true, y_pred, task_type="regression", show_plot=True)`
Evaluate model performance with metrics and plots.

#### `feature_importance(model, feature_names=None, top_n=20, show_plot=True)`
Extract and display feature importance.

#### `baseline_models(X_train, y_train, X_test, y_test, task_type="regression", include_mean=True, include_linear=True, include_rf=True)`
Train and evaluate baseline models.

### Visualization

#### `line_chart(df, x, y, title="Line Chart", x_label=None, y_label=None, height=400)`
Create an interactive line chart.

#### `bar_chart(df, x, y, title="Bar Chart", x_label=None, y_label=None, orientation="v", height=400, color=None)`
Create an interactive bar chart.

#### `forecast_plot(months, values, forecast=None, confidence_interval=None, title="Forecast", x_label="Time", y_label="Value", height=500)`
Plot forecast with optional confidence intervals.

#### `importance_plot(importance_df, feature_col="feature", importance_col="importance", title="Feature Importance", top_n=20, height=500)`
Create interactive feature importance plot.

## Requirements

- Python >= 3.8
- streamlit >= 1.28.0
- pandas >= 1.5.0
- numpy >= 1.23.0
- scikit-learn >= 1.2.0
- plotly >= 5.14.0
- matplotlib >= 3.6.0
- seaborn >= 0.12.0
- scipy >= 1.9.0

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.

## Use Cases

This library is perfect for:

- Portfolio Projects - Quickly build impressive ML dashboards
- Internal Tools - Standardize ML workflows across teams
- Rapid Prototyping - Get from idea to working dashboard in minutes
- Learning - Understand best practices for Streamlit ML apps

## Related Projects

If you use this library in your projects, consider linking back to this repo in your README:

```markdown
Uses shared utilities from [streamlit-ml-utils](https://github.com/niewolski/streamlit-ml-utils)
```
