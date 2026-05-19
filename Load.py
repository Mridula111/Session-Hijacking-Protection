# STEP 1 & 2: Load and Clean
import pandas as pd
data = pd.read_csv('features_ready.csv').dropna()

# STEP 3: Features and Target
X = data[['mean_dwell', 'std_dwell', 'mean_flight', 'std_flight']]
y = data['label']

# STEP 4: 80/20 Split
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)