import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import roc_auc_score, classification_report
from sklearn.preprocessing import StandardScaler
import joblib as jb

print("Loading data...")
df = pd.read_csv('operations_synthetic.csv')
print(f"Data shape: {df.shape}")

features = ['team_size', 'workload_hours', 'complexity_score', 'deadline_gap', 
            'past_delay', 'workload_per_person']
X, y = df[features], df['delayed']

print("Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

print("Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("Training XGBoost model with GridSearch...")
param_grid = {
    'n_estimators': [100, 200],
    'max_depth': [3, 5],
    'learning_rate': [0.1, 0.2]
}
model = xgb.XGBClassifier(random_state=42, eval_metric='auc')
grid_search = GridSearchCV(model, param_grid, cv=5, scoring='roc_auc')
grid_search.fit(X_train_scaled, y_train)

print("Evaluating model...")
best_model = grid_search.best_estimator_
y_pred_proba = best_model.predict_proba(X_test_scaled)[:, 1]
auc_score = roc_auc_score(y_test, y_pred_proba)

print(f"\nBest Params: {grid_search.best_params_}")
print(f"AUC Score: {auc_score:.3f}")
print("\nClassification Report:")
print(classification_report(y_test, best_model.predict(X_test_scaled)))

print("\nSaving model and scaler...")
jb.dump(best_model, 'delay_risk_model.pkl')
jb.dump(scaler, 'scaler.pkl')
print("✅ Model trained and saved: delay_risk_model.pkl + scaler.pkl")
