# 📊 RetailPulse – AI-Powered Customer Analytics & Demand Forecasting Platform

> **Predictive Demand • Customer Segmentation • Churn Analysis • Inventory Optimization**

RetailPulse is an **end-to-end AI-powered retail analytics platform** designed to help businesses make intelligent, data-driven decisions using **Machine Learning, Forecasting, Customer Analytics, and MLOps**.

The platform helps retail businesses:

✅ Forecast future demand  
✅ Segment customers intelligently  
✅ Predict customer churn  
✅ Optimize inventory management  
✅ Monitor data drift in production  
✅ Track ML experiments professionally  

---

# 🚀 Project Overview

Retail businesses often struggle with:

- Poor demand forecasting
- Overstocking or understocking
- Customer churn
- Lack of customer insights
- Inventory mismanagement
- Inefficient business decisions

**RetailPulse** solves these problems using:

- **Customer Segmentation**
- **Demand Forecasting**
- **Churn Prediction**
- **Inventory Optimization**
- **Data Drift Monitoring**
- **MLOps Practices**

This system combines **Machine Learning + Time Series Forecasting + Business Intelligence Dashboard** to generate actionable retail insights.

---

# 🎯 Business Problem

Retail businesses lose significant revenue due to:

- Incorrect demand forecasting
- Customer churn
- Poor inventory planning
- Lack of customer segmentation

RetailPulse provides an **AI-driven analytics platform** to help retailers:

- Reduce stockouts
- Improve customer retention
- Increase revenue
- Make data-driven decisions
- Optimize inventory planning

---

# ✨ Key Features

## 1️⃣ Customer Segmentation

Uses **RFM Analysis + KMeans Clustering** to segment customers into meaningful business groups.

### Customer Segments

- 👑 VIP Customers
- 💎 Loyal Customers
- 🛍 Regular Customers
- 📉 Low Value Customers

### Techniques Used
- RFM Analysis
- KMeans Clustering
- StandardScaler
- Silhouette Score Evaluation

---

## 2️⃣ Demand Forecasting

Predicts future retail demand using:

### Models Used
- Prophet
- LSTM (Long Short-Term Memory)
- Hybrid Forecasting Model

Provides **30-day future sales prediction**.

### Forecasting Features
- Daily sales prediction
- Trend analysis
- Seasonality detection
- Hybrid forecasting

---

## 3️⃣ Churn Prediction

Predicts customers likely to stop purchasing.

### Model Used
- XGBoost Classifier

### Features Used
- Recency
- Frequency
- Monetary

### Metrics
- Classification Report
- ROC-AUC Score
- Feature Importance

---

## 4️⃣ Inventory Optimization

Recommends optimal inventory stock levels using forecasted demand.

### Features
- Reorder Point Calculation
- Safety Stock Calculation
- Recommended Inventory Planning

Helps reduce:

✅ Overstocking  
✅ Understocking  

---

## 5️⃣ Data Drift Detection

Monitors changes in customer behavior and model inputs over time.

### Technique Used
- Kolmogorov-Smirnov (KS Test)

### Purpose
- Detect production drift
- Monitor data quality
- Prevent model degradation

---

## 6️⃣ Hyperparameter Tuning

Optimizes ML model performance using:

### Tool Used
- Optuna

Helps find:

- Best Parameters
- Best Model Configuration
- Improved Accuracy

---

## 7️⃣ MLflow Experiment Tracking

Tracks:

- Model Parameters
- Metrics
- Experiments
- Training Results

Provides reproducibility and model monitoring.

---

## 8️⃣ Interactive Dashboard

Built with **Streamlit** for business analytics.

### Dashboard Modules

#### 📈 Demand Forecasting
- Forecast Visualization
- Demand Multiplier
- Forecast Download

#### 👥 Customer Intelligence
- Customer Segmentation
- Revenue Analysis
- Churn Risk Monitoring

#### 📦 Inventory Optimization
- Stock Recommendation
- Inventory Adjustment

#### ⚠ Alerts & Monitoring
- Churn Alerts
- Inventory Alerts

---

# 🏗 Project Architecture

```text
                    ┌─────────────────┐
                    │   Raw Sales Data │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Data Cleaning   │
                    └────────┬────────┘
                             ↓
                    ┌─────────────────┐
                    │ Feature Engineering
                    │ (RFM Features)
                    └────────┬────────┘
                             ↓
              ┌──────────────┼──────────────┐
              ↓                              ↓
    ┌────────────────┐          ┌──────────────────┐
    │ Segmentation   │          │ Time Series      │
    │ (KMeans)       │          │ Preparation      │
    └───────┬────────┘          └────────┬─────────┘
            ↓                             ↓
    ┌────────────────┐         ┌──────────────────┐
    │ Churn Model    │         │ Prophet + LSTM   │
    └───────┬────────┘         └────────┬─────────┘
            ↓                             ↓
            └──────────────┬─────────────┘
                           ↓
                ┌────────────────────┐
                │ Inventory Planning │
                └─────────┬──────────┘
                          ↓
                ┌────────────────────┐
                │ Streamlit Dashboard│
                └────────────────────┘
```

---

# 📂 Final Project Structure

```text
RetailPulse_Project/
│── airflow/
│
│── data/
│   ├── raw/
│   │   └── sales.csv
│   │
│   └── processed/
│       ├── cleaned_data.csv
│       ├── rfm.csv
│       ├── segmented_customers.csv
│       ├── labeled_customers.csv
│       ├── timeseries.csv
│       ├── forecast.csv
│       ├── hybrid_forecast.csv
│       ├── churn_predictions.csv
│       └── inventory_plan.csv
│
│── models/
│   ├── kmeans_model.pkl
│   ├── scaler.pkl
│   └── lstm_model.h5
│
│── notebooks/
│   ├── eda.ipynb
│   └── model_experiments.ipynb
│
│── reports/
│   ├── data_drift.png
│   ├── elbow_method.png
│   ├── customer_segments.png
│   ├── forecast_plot.png
│   └── forecast_components.png
│
│── src/
│   ├── data_processing/
│   ├── features/
│   ├── models/
│   ├── pipeline/
│   └── visualization/
│
│── requirements.txt
│── README.md
│── .gitignore
│── LICENSE
```

---

# 🛠 Technology Stack

| Category | Technology |
|----------|-------------|
| Language | Python |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Plotly |
| Machine Learning | Scikit-learn |
| Forecasting | Prophet |
| Deep Learning | TensorFlow / Keras |
| Churn Prediction | XGBoost |
| Hyperparameter Tuning | Optuna |
| Experiment Tracking | MLflow |
| Dashboard | Streamlit |
| Statistics | Statsmodels, SciPy |

---

# ⚙ Installation

## Clone Repository

```bash
git clone <your_repository_link>
cd RetailPulse_Project
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Complete ML Pipeline

Run the complete AI pipeline:

```bash
python src/pipeline/pipeline.py
```

---

## 🔄 Pipeline Workflow

```text
Clean Data
    ↓
Feature Engineering (RFM)
    ↓
Customer Segmentation
    ↓
Customer Labeling
    ↓
Model Evaluation
    ↓
Optuna Hyperparameter Tuning
    ↓
MLflow Experiment Tracking
    ↓
Time Series Preparation
    ↓
Prophet Forecasting
    ↓
LSTM Training
    ↓
Hybrid Forecasting
    ↓
Churn Prediction
    ↓
Inventory Optimization
    ↓
Data Drift Detection
```

---

## ⚙ Pipeline Execution Order

```python
steps = [
    ("Clean Data", "src/data_processing/clean_data.py"),
    ("Feature Engineering", "src/features/build_features.py"),
    ("Customer Segmentation", "src/models/segmentation.py"),
    ("Label Customer", "src/models/label_customers.py"),
    ("Model Evaluation", "src/models/evaluate_model.py"),
    ("Optuna Hyperparameter Tuning", "src/models/optuna_tuning.py"),
    ("MLflow Experiment Tracking", "src/models/mlflow_tracking.py"),
    ("Time Series", "src/data_processing/time_series.py"),
    ("Prophet Forecast", "src/models/forecast_prophet.py"),
    ("LSTM Model", "src/models/lstm_model.py"),
    ("Hybrid Forecast", "src/models/hybrid_forecast.py"),
    ("Churn Prediction", "src/models/churn_prediction.py"),
    ("Inventory Optimization", "src/models/inventory_optimization.py"),
    ("Data Drift Detection", "src/models/data_drift.py")
]
```

---

# 📊 Running the Dashboard

Launch Streamlit dashboard:

```bash
streamlit run src/visualization/dashboard.py
```

Open browser:

```text
http://localhost:8501
```

---

# 📌 Dashboard Features

### 📈 Forecast Dashboard
- Sales Demand Forecasting
- Forecast Multiplier
- Download Forecast CSV

### 👥 Customer Dashboard
- Customer Segmentation
- Revenue Insights
- Churn Risk Analysis

### 📦 Inventory Dashboard
- Recommended Stock Planning
- Safety Stock Analysis

### ⚠ Monitoring Dashboard
- Churn Alerts
- Inventory Monitoring

---

# 📊 Generated Outputs

After pipeline execution:

```text
cleaned_data.csv
rfm.csv
segmented_customers.csv
labeled_customers.csv
timeseries.csv
forecast.csv
hybrid_forecast.csv
churn_predictions.csv
inventory_plan.csv
```

---

# 📈 Model Evaluation

### Clustering
- Silhouette Score

### Forecasting
- MAPE (Mean Absolute Percentage Error)

### Classification
- ROC-AUC Score
- Classification Report

---

# 🔮 Future Improvements

- Apache Airflow DAG Automation
- Docker Deployment
- Kubernetes Scaling
- PostgreSQL Database
- Real-time Analytics
- SHAP Explainability
- CI/CD Pipeline
- Cloud Deployment (AWS/GCP)

---

# 📚 Learnings from Project

Through this project:

- Built end-to-end ML pipeline
- Learned time-series forecasting
- Implemented MLOps concepts
- Used MLflow tracking
- Applied Optuna tuning
- Built interactive dashboards
- Learned production-ready project structure

---

# 👩‍💻 Author

## **Sakshi Patil**

Final Year Computer Engineering Student  
AI/ML Engineer | Data Science Enthusiast | Web Developer

### Skills
- Python
- Machine Learning
- Deep Learning
- NLP
- Streamlit
- React.js
- Flutter
- Data Science

---

# 📜 License

This project is developed for:

- Educational Purpose
- Portfolio Showcase
- Zidio Data Science & Analytics Submission

---

⭐ If you found this project useful, consider giving it a star!