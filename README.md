# Credit Card Fraud Detection

End-to-end machine learning system to detect fraudulent credit card transactions.

## Problem
Fraud is rare (about 0.17% of transactions). Missing fraud is costly, but blocking legitimate customers is costly too. This project builds and evaluates models with metrics that fit that reality.

## Dataset
[Kaggle: Credit Card Fraud Detection (ULB)](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
284,807 transactions, 492 frauds. Download `creditcard.csv` and place it in `data/raw/`.

## Results so far
| Model | PR-AUC |
|---|---|
| Logistic Regression (baseline) | 0.716 |

## Roadmap
- [x] EDA
- [x] Baseline model
- [ ] Random Forest and XGBoost
- [ ] Class weights vs SMOTE
- [ ] Cost-based threshold
- [ ] SHAP explainability
- [ ] FastAPI, Docker, Streamlit
- [ ] Drift monitoring

## How to run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```