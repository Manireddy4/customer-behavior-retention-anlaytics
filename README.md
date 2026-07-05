# 📊 Customer Behavior Intelligence & Retention Analytics

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-Machine_Learning-orange)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)

👉 **Live Application:** [Open Streamlit App] (https://customer-behavior-intelligence-retention-analytics-jrezdub7guf.streamlit.app)

---

Customer retention is one of the most important business challenges for subscription-based organizations. Predicting customer churn allows businesses to identify at-risk customers early and implement proactive retention strategies.

This project presents an end-to-end Machine Learning solution that predicts customer churn using customer subscription details, account information, and service usage patterns. The application provides real-time predictions through an interactive Streamlit interface and also recommends suitable retention actions based on the prediction.

---

# 📸 Application Preview

### Dashboard Preview

![Dashboard](dashboard_preview.png)

### Prediction Interface

![Prediction Interface](prediction_interface.png)

### Prediction Result

![Prediction Result](prediction_result.png)

---

# 🎯 Business Objective

Customer churn directly impacts business growth and revenue. This application demonstrates how predictive analytics can support customer retention by identifying customers who are likely to discontinue a service.

The objective is to help businesses make informed, data-driven decisions using Machine Learning.

---

# 📂 Dataset Information

This project uses the **IBM Telco Customer Churn Dataset**, a publicly available dataset containing customer demographics, subscribed services, payment information, account details, and churn labels.

The dataset was preprocessed by handling missing values, encoding categorical variables, and applying feature scaling before training the machine learning model.

### Dataset Source

[Kaggle – IBM Telco Customer Churn Dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

---

# ✨ Project Highlights

* End-to-End Machine Learning Workflow
* Interactive Streamlit Web Application
* Real-Time Customer Churn Prediction
* Customer Retention Recommendations
* Feature Scaling & Data Preprocessing
* Business-Oriented Dashboard
* Clean and User-Friendly Interface

---

# 🧠 Machine Learning Workflow

## 1. Data Preprocessing

* Processed missing values
* Encoded categorical features
* Applied feature scaling
* Prepared customer attributes for prediction

---

## 2. Model Development

Machine Learning models evaluated:

* Logistic Regression
* Random Forest Classifier

The best-performing model was exported using Joblib and integrated into the application.

---

## 3. Model Evaluation

Model performance was evaluated using:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC Score

These evaluation metrics were used to validate the predictive performance of the trained model.

---

## 4. Model Deployment

The trained model is deployed through Streamlit, allowing users to:

* Enter customer information
* Predict customer churn
* View churn probability
* Receive business-oriented retention recommendations

---

# 🚀 Application Features

* Interactive Customer Profile Form
* Real-Time Churn Prediction
* Churn Probability Score
* Customer Retention Status
* Personalized Retention Recommendation
* Responsive Streamlit Interface

---

# 📊 Input Features

The prediction model analyzes:

* Customer Tenure
* Monthly Subscription Fee
* Total Customer Spend
* Subscription Plan
* Internet Connection Type
* Technical Support Service
* Online Security Package
* Preferred Payment Method
* Device Protection Plan
* Multiple Phone Connections

---

# 📈 Prediction Output

The application provides:

* Customer Status
* Churn Probability (%)
* Recommended Retention Action

---

# 🛠 Deployment

### Clone Repository

```bash
git clone https://github.com/mahithareddymankala/customer-behavior-intelligence-retention-analytics.git
```

### Navigate to Project Folder

```bash
cd customer-behavior-intelligence-retention-analytics
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run customer_retention_app.py
```

---

# 🧰 Tech Stack

| Technology   | Purpose             |
| ------------ | ------------------- |
| Python       | Core Development    |
| Pandas       | Data Processing     |
| NumPy        | Numerical Computing |
| Scikit-learn | Machine Learning    |
| Joblib       | Model Serialization |
| Streamlit    | Web Application     |
| GitHub       | Version Control     |
| Kaggle       | Dataset Source      |

---

# 📁 Project Structure
---

customer-behavior-intelligence-retention-analytics/
│
├── customer_retention_app.py
├── retention_model.pkl
├── feature_scaler.pkl
├── feature_schema.pkl
├── dashboard_preview.png
├── prediction_interface.png
├── prediction_result.png
├── requirements.txt
├── README.md

---
# ⚠️ Limitations

* The model is trained using a publicly available dataset and may not generalize to every business environment.
* Prediction quality depends on the accuracy and completeness of the provided customer information.
* Machine learning predictions should complement business judgment rather than replace it.

---

# 🔮 Future Enhancements

* Customer Segmentation Dashboard
* Explainable AI (SHAP)
* Business KPI Dashboard
* Model Performance Comparison
* Cloud-Based Deployment
* Batch Customer Prediction

---

# 🤝 Connect

Suggestions and feedback are always welcome.

🔗 **GitHub Repository:**
 https://github.com/manireddy4/customer-behavior-retention-analytics 


🔗 **LinkedIn:** https://www.linkedin.com/in/manireddy9

If you found this project helpful, consider giving the repository a ⭐.
