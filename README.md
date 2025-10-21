# ⚡ Electricity Demand Forecasting and Analytics Dashboard

This project analyzes and forecasts **electricity demand and price (RRP)** across five Australian regions using Python-based machine learning models and a Power BI dashboard.  
It demonstrates a complete data science workflow — from **data collection and feature engineering** to **modeling, evaluation, and business visualization**.

---

## 🧠 Project Overview

The goal of this project is to forecast regional electricity demand (TOTALDEMAND) and market prices (RRP) for five major Australian electricity stations:

- **NSW1 (New South Wales)**
- **QLD1 (Queensland)**
- **VIC1 (Victoria)**
- **SA1 (South Australia)**
- **TAS1 (Tasmania)**

Data was collected from **AEMO (Australian Energy Market Operator)** between **August 2024 – August 2025**.

---

## ⚙️ Workflow Summary

### 1️⃣ Data Preparation
- Downloaded and merged CSVs for five regional stations.
- Added **time-based features**:
  - Hour, Minute, Month, Quarter, Weekday, Holidays
  - Cyclical encodings:  
    `sin(2πt/48)` and `cos(2πt/48)` for hourly seasonality  
  - Derived `Time²` for trend patterns.
- Combined into a single tidy dataframe with columns:
ds | TOTALDEMAND | RRP | Station | Location | Latitude | Longitude | Week | Month | TimeOfDay | isWeekend | Type

---

### 2️⃣ Exploratory Analysis
Performed detailed **EDA and statistical diagnostics**, including:
- **Trend, Seasonality, and Noise Decomposition**
- **Autocorrelation (ACF/PACF) analysis**
- **Feature correlation heatmap**
- **Boxplots** showing demand by month, quarter, weekday, and holiday effect
- **Daily and hourly demand distribution patterns**

---

### 3️⃣ Forecasting Models
Implemented and compared multiple forecasting models using **[Darts](https://github.com/unit8co/darts)** and custom pipelines:

| Model | Description | Framework |
|--------|--------------|------------|
| GlobalNaiveSeasonal | Baseline model capturing recurring seasonal patterns | Darts |
| LSTM | Sequence-to-sequence recurrent model for multi-step time forecasting | PyTorch/Darts |
| XGBoost | Tree-based regression with lagged features for short-term forecasting | Darts/XGBoost |

Each model was evaluated using:
- **MAE (Mean Absolute Error)**
- **MSE (Mean Squared Error)**
- **R² Score**

Results and metrics were stored in a summary table for Power BI.

---

### 4️⃣ Power BI Visualization

Created a professional **Power BI Dashboard** with two main pages:

#### 📈 Historical Dashboard
- Total and average electricity demand by region, time of day, and month  
- Weekday vs weekend demand share  
- Regional demand on an **interactive map**  
- Demand trend by station over time  
- Average RRP and demand patterns during different hours

#### 🔮 Forecast Dashboard
- Forecasted demand and RRP for next 2 weeks (by station)  
- Model comparison (LSTM, XGBoost, GlobalNaiveSeasonal) with MAE, MSE, R²  
- Combined visualization of predicted vs actual demand  
- DAX measures for model evaluation and filter toggling

---

## 🧰 Tech Stack

| Category | Tools |
|-----------|-------|
| **Programming** | Python, Pandas, NumPy, Matplotlib, Seaborn |
| **Modeling** | Darts, XGBoost, PyTorch |
| **Visualization** | Power BI Desktop, DAX |
| **Feature Engineering** | Date-time transformations, Fourier features |
| **Evaluation Metrics** | MAE, MSE, R² |

---

## 📊 Dashboard Demo

```markdown
![Power BI Walkthrough](./PowerBI/dashboard_demo.gif)
