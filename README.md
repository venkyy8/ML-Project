# 🏦 Loan Approval Prediction System

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)

## 📌 Project Overview
Financial institutions receive thousands of loan applications daily. Manually verifying and approving these applications is time-consuming and prone to human error. 

This project builds an end-to-end Machine Learning pipeline to **automate the loan approval process**. By analyzing an applicant's demographic data, financial history (like CIBIL score), and asset values, the model predicts whether a loan should be **Approved** or **Rejected**.

---

## 📊 Dataset & Features
The dataset (`loan_approval_dataset.csv`) contains information on loan applicants. 

**Key Features:**
*   `no_of_dependents`: Number of dependents the applicant has.
*   `education`: Graduate / Not Graduate.
*   `self_employed`: Yes / No.
*   `income_annum`: Annual income of the applicant.
*   `loan_amount`: Requested loan amount.
*   `loan_term`: Loan repayment term.
*   `cibil_score`: Applicant's credit score (highly predictive).
*   `residential_assets_value`, `commercial_assets_value`, `luxury_assets_value`, `bank_asset_value`: Collateral and asset history.

**Target Variable:**
*   `loan_status`: Approved / Rejected.

---

## 🧹 Data Cleaning & Preprocessing
Real-world data is messy. A significant portion of this project focuses on cleaning the data before feeding it to a model:

1.  **Column Name Formatting:** Removed leading and trailing spaces from all column names (e.g., `' loan_id'` became `'loan_id'`) using `df.columns.str.strip()`.
2.  **Fixing Categorical Text:** Discovered hidden leading spaces in text columns like `self_employed` (`' Yes'` -> `'Yes'`) and `education` (`' Graduate'` -> `'Graduate'`). If left untreated, these string mismatches would confuse the Machine Learning model.
3.  **Exploratory Data Analysis (EDA):** Plotted distributions to understand the relationship between features (like CIBIL score and loan status).
4.  **Feature Encoding & Scaling:** (Planned/Executed in notebook) Converting categorical variables into numerical format and scaling numerical features for optimal model performance.

---

## 🤖 Machine Learning Models
*(Note: Update this section with the exact models you tested if you extended the notebook)*

This project benchmarks various classification algorithms to find the most reliable predictor for loan approval:
*   **Logistic Regression** (Baseline)
*   **Random Forest Classifier**
*   **XGBoost Classifier**
*   **Decision Tree Classifier**

### 📈 Evaluation Metrics
Because loan approval is a high-stakes decision, **Accuracy alone is not enough**. The models are evaluated using:
*   **Precision:** (If we approve a loan, how often is it actually a good loan?)
*   **Recall:** (Out of all good loans, how many are we successfully approving?)
*   **F1-Score:** The balance between Precision and Recall.
*   **ROC-AUC:** The model's ability to separate good loans from bad loans.

---

## 📁 Repository Structure
```text
├── data/                   # Raw and processed datasets
│   └── loan_approval_dataset.csv
├── notebooks/              # Jupyter Notebooks
│   └── LOAN.ipynb          # Main EDA and Modeling notebook
├── src/                    # Modular Python scripts (optional)
│   ├── preprocess.py       # Data cleaning logic
│   └── train.py            # Model training logic
├── requirements.txt        # Python dependencies
└── README.md
