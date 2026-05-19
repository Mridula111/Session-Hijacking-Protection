import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import joblib

# 1. Load the features
try:
    data = pd.read_csv('features_ready.csv')
    data = data.dropna()
except FileNotFoundError:
    print("Error: features_ready.csv not found. Run preprocess.py first!")
    exit()

# 2. Define Inputs (X) and Target (y)
X = data[['mean_dwell', 'std_dwell', 'mean_flight', 'std_flight']]
y = data['label']

# 80% train, 20% test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- RANDOM FOREST (Primary Model) ---
print("Training Random Forest...")
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)
y_pred_rf = rf_model.predict(X_test)
rf_acc = accuracy_score(y_test, y_pred_rf)

# --- SVM ---
print("Training SVM...")
svm_model = SVC(kernel='rbf', probability=True)
svm_model.fit(X_train, y_train)
svm_acc = accuracy_score(y_test, svm_model.predict(X_test))

# --- LOGISTIC REGRESSION ---
print("Training Logistic Regression...")
lr_model = LogisticRegression()
lr_model.fit(X_train, y_train)
lr_acc = accuracy_score(y_test, lr_model.predict(X_test))

# --- OUTPUT RESULTS ---
print("\n" + "="*30)
print("   PERFORMANCE REPORT (RF)")
print("="*30)
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred_rf))
print("\nDetailed Metrics:")
print(classification_report(y_test, y_pred_rf))

print("\n" + "="*30)
print("   ALGORITHM COMPARISON")
print("="*30)
print(f"Random Forest Accuracy:  {rf_acc:.2f}")
print(f"SVM Accuracy:            {svm_acc:.2f}")
print(f"Logistic Regression Acc: {lr_acc:.2f}")
print("="*30)

# Save the best model
joblib.dump(rf_model, 'keystroke_model.pkl')
print("\nSUCCESS: Random Forest saved as 'keystroke_model.pkl'!")