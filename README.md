# 🏢 Telecom Customer Churn Prediction & Model Benchmarking

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E)
![XGBoost](https://img.shields.io/badge/XGBoost-1.7%2B-179c7d)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458)

## 📌 Project Overview
Customer churn is one of the most critical metrics for subscription-based businesses. Acquiring a new customer is far more expensive than retaining an existing one. 

This project builds an end-to-end Machine Learning pipeline to predict whether a telecom customer will churn (leave the company) based on their demographics, account information, and service usage. 

Instead of relying on a single algorithm, this project **benchmarks 10 different Machine Learning models** using Cross-Validation and Hyperparameter Tuning to find the most business-viable solution.

---

## 📊 Dataset
*   **Source:** Telco Customer Churn Dataset
*   **Size:** 7,043 rows, 21 columns
*   **Target Variable:** `Churn` (Binary: Yes/No)

### 🧹 Data Cleaning & Preprocessing
1.  **Dropped Irrelevant Features:** Removed `customerID` as unique identifiers add noise, not predictive power.
2.  **Handled Missing/Corrupted Values:** The `TotalCharges` column contained blank spaces (`" "`). Filtered out the 11 rows (mostly new customers with `tenure=0`) and converted the column from string to float.
3.  **Stratified Split:** Used `train_test_split(..., stratify=y)` to ensure the 26% churn / 74% stay ratio remains identical in both training and test sets.
4.  **Feature Scaling:** Applied `StandardScaler` to normalize numerical features. This is critical for distance-based models (KNN, SVM) and linear models (Logistic Regression) so that large numbers (like `TotalCharges: 4000`) don't overpower small numbers.

---

## 🤖 The Models Evaluated
We tested 10 distinct algorithms, ranging from simple linear models to complex ensemble trees:

1.  **Logistic Regression** (Linear Baseline)
2.  **Decision Tree**
3.  **Random Forest**
4.  **Extra Trees**
5.  **Gradient Boosting**
6.  **AdaBoost**
7.  **K-Nearest Neighbors (KNN)**
8.  **Support Vector Machine (SVM)**
9.  **XGBoost**
10. **LightGBM**

### ⚙️ Hyperparameter Tuning
To optimize each model, we utilized **`RandomizedSearchCV`**:
*   **Why Randomized?** Testing every combination (GridSearch) is computationally expensive. Randomized Search samples 5 random combinations, drastically reducing training time while maintaining high accuracy.
*   **Cross-Validation (cv=3):** Each model was trained 3 times on different data splits to ensure the results were robust and not just a result of "lucky" data.

---

## 🏆 Model Comparison Results

After running the full pipeline, here is the leaderboard (sorted by Accuracy):

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **XGBoost** | **80.3%** | 66.1% | 53.2% | 58.9% | **0.840** |
| **Logistic Regression** | 80.0% | 63.8% | **57.2%** | **60.3%** | 0.835 |
| SVM | 79.6% | 63.4% | 54.8% | 58.8% | 0.827 |
| Gradient Boosting | 79.6% | 65.1% | 50.0% | 56.5% | 0.840 |
| LightGBM | 79.6% | 63.2% | 55.6% | 59.1% | 0.834 |
| Random Forest | 79.1% | 63.1% | 51.3% | 56.6% | 0.832 |
| Decision Tree | 77.8% | 65.5% | 35.0% | 45.6% | 0.806 |
| KNN | 75.0% | 53.1% | 51.3% | 52.2% | 0.775 |

### 💡 Key Findings & Business Insights:
1.  **Simple beats Complex:** **Logistic Regression** (a simple linear model) actually achieved the highest **F1-Score (60.3%)** and **Recall (57.2%)**. It beat highly complex models like Random Forest.
2.  **The Precision-Recall Tradeoff:** XGBoost had the highest Accuracy (80.3%) and Precision (66.1%). However, its Recall was lower. 
3.  **Business Decision:** If the telecom company has a **cheap retention offer** (e.g., a discount email), they should use **Logistic Regression** to catch as many potential churners as possible (High Recall). If the offer is **expensive** (e.g., a free phone), they should use **XGBoost** to only target customers they are absolutely certain will leave (High Precision).

---

## 📁 Repository Structure
```text
├── data/                   # Raw and processed datasets
├── notebooks/              # Jupyter Notebooks for EDA and modeling
│   ├── 01_data_cleaning.ipynb
│   └── 02_model_benchmarking.ipynb
├── src/                    # Modular Python scripts
│   ├── preprocess.py       # Data cleaning and scaling
│   └── train.py            # Training and tuning loops
├── requirements.txt        # Dependencies
└── README.md
