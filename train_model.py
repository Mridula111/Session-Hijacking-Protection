import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib

# 1. Load the features
try:
    data = pd.read_csv('features_ready.csv')
    # Extra safety check for NaNs
    data = data.dropna()
except FileNotFoundError:
    print("Error: features_ready.csv not found. Run preprocess.py first!")
    exit()

# 2. Define Inputs (X) and Target (y)
X = data[['mean_dwell', 'std_dwell', 'mean_flight', 'std_flight']]
y = data['label']

#80% train, 20% test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#Train the Random Forest
print("Training the Random Forest model...")
model = RandomForestClassifier(n_estimators=100, max_depth=None, random_state=42)
model.fit(X_train, y_train)

#Scoreboard
y_pred = model.predict(X_test)
print("\n--- PERFORMANCE REPORT ---")
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nDetailed Metrics:")
print(classification_report(y_test, y_pred))

joblib.dump(model, 'keystroke_model.pkl')
print("\nSUCCESS: Model saved as 'keystroke_model.pkl'!")