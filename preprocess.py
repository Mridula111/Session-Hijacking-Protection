import pandas as pd

# 1. Load data, skipping the first row (the old header) 
# and naming the columns ourselves to be 100% sure.
try:
    df = pd.read_csv('data.csv', sep='\s+', engine='python', skiprows=1, 
                    names=['Key', 'Dwell', 'Flight', 'Label'])
    print(f"Loaded {len(df)} rows.")
    print(f"Columns in memory: {df.columns.tolist()}")
except Exception as e:
    print(f"Error: {e}")
    exit()

def extract_features(data, window_size=10):
    features = []
    for i in range(0, len(data) - window_size + 1):
        window = data.iloc[i:i + window_size]
        
        # We use ['Label'] which we just defined in the names list above
        label = window['Label'].iloc[0]
        
        features.append({
            'mean_dwell': window['Dwell'].mean(),
            'std_dwell': window['Dwell'].std(),
            'mean_flight': window['Flight'].mean(),
            'std_flight': window['Flight'].std(),
            'label': label
        })
    return pd.DataFrame(features)

processed_df = extract_features(df)
processed_df = processed_df.dropna()
processed_df.to_csv('features_ready.csv', index=False)

print(f"SUCCESS! Created {len(processed_df)} feature vectors.")