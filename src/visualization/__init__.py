# 📊 RetailPulse – AI-Powered Customer Analytics & Demand Forecasting Platform

RetailPulse is an **end-to-end AI-powered retail analytics platform** designed to help businesses make data-driven decisions using Machine Learning and Data Science.

The platform provides:

✅ Customer Segmentation  
✅ Demand Forecasting  
✅ Churn Prediction  
✅ Inventory Optimization  
✅ Interactive Dashboard

---

# 🚀 Project Overview

Retail businesses often struggle with:

- Poor demand forecasting
- Customer churn
- Overstocking or understocking
- Lack of customer insights

RetailPulse solves these problems using:

- **Machine Learning**
- **Time-Series Forecasting**
- **Customer Analytics**
- **MLOps Concepts**
- **Interactive Business Dashboard**

---

# 🧠 Features

### 1. Customer Segmentation
Uses **RFM Analysis + KMeans Clustering** to segment customers into:

- VIP Customers
- Loyal Customers
- Regular Customers
- Low Value Customers

---

### 2. Demand Forecasting
Forecasts future retail demand using:

- Prophet
- LSTM Neural Network
- Hybrid Forecasting Model

Provides **30-day sales prediction**.

---

### 3. Churn Prediction
Predicts customer churn risk using:

- XGBoost Classifier

Identifies customers likely to stop purchasing.

---

### 4. Inventory Optimization
Uses predicted demand to recommend:

- Reorder Point
- Safety Stock
- Recommended Inventory Level

---

### 5. Data Drift Detection
Detects changes in customer behavior using:

- KS Test

Helps monitor model performance in production.

---

### 6. MLflow Tracking
Tracks:

- Model Parameters
- Metrics
- Experiments

For reproducibility and monitoring.

---

### 7. Interactive Dashboard
Built with **Streamlit** for business analytics.

Modules include:

- Forecasting Dashboard
- Customer Intelligence
- Inventory Monitoring
- Alerts & Monitoring

---

# 🏗 Project Architecture

```text
Raw Data
   ↓
Data Cleaning
   ↓
Feature Engineering (RFM)
   ↓
Customer Segmentation
   ↓
Customer Labeling
   ↓
Demand Forecasting
   ↓
Churn Prediction
   ↓
Inventory Optimization
   ↓
Interactive Dashboard
```

---

# 🛠 Technology Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Forecasting | Prophet, LSTM |
| Deep Learning | TensorFlow/Keras |
| Dashboard | Streamlit |
| Visualization | Plotly, Matplotlib |
| Experiment Tracking | MLflow |
| Hyperparameter Tuning | Optuna |

---

# 📂 Project Structure

```text
RetailPulse_Project/
│── data/
│── models/
│── notebooks/
│── reports/
│── src/
│── requirements.txt
│── README.md
```

---

# ⚙ Installation

Clone Repository

```bash
git clone <repository_url>
cd RetailPulse_Project
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

### Windows
```bash
venv\Scripts\activate
```

### Mac/Linux
```bash
source venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running Pipeline

Run complete pipeline:

```bash
python src/pipeline/pipeline.py
```

This executes:

1. Data Cleaning  
2. Feature Engineering  
3. Customer Segmentation  
4. Labeling  
5. Evaluation  
6. Forecasting  
7. Churn Prediction  
8. Inventory Optimization

---

# 📈 Run Dashboard

```bash
streamlit run src/visualization/dashboard.py
```

---

# 📊 Model Performance

### Forecasting
- Prophet Forecasting
- LSTM Forecasting
- Hybrid Forecast

### Clustering
- Silhouette Score Evaluation

### Classification
- ROC-AUC Score
- Classification Report

---

# 📦 Outputs Generated

Generated files:

```text
cleaned_data.csv
rfm.csv
segmented_customers.csv
forecast.csv
hybrid_forecast.csv
churn_predictions.csv
inventory_plan.csv
```

---

# 🔮 Future Improvements

- Airflow Pipeline Automation
- Docker Deployment
- Kubernetes Scaling
- Real-time Forecasting
- SHAP Explainability
- PostgreSQL Integration
- CI/CD Deployment

---

# 👩‍💻 Author

**Sakshi Patil**  
AI/ML Engineer | Data Science Enthusiast | Computer Engineer

---

# 📜 License

This project is for educational and portfolio purposes.