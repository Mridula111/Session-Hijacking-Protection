from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app) 

# Load the trained model
try:
    model = joblib.load('keystroke_model.pkl')
    print("--- 0.96 Accuracy Model Loaded ---")
except Exception as e:
    print(f"Error loading model: {e}")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        dwells = [float(d) for d in data['dwells']]
        flights = [float(f) for f in data['flights']]
        
        # Feature Engineering (Mean and Std Dev)
        features = np.array([[
            np.mean(dwells),
            np.std(dwells),
            np.mean(flights),
            np.std(flights)
        ]])
        
        prediction = model.predict(features)[0]
        
        # Live Terminal Feedback for Demo
        status = "✅ AUTHORIZED" if prediction == 1 else "⚠️ HIJACKER DETECTED"
        print(f"Prediction: {status} | Variance Score: {np.std(dwells):.2f}")
        
        return jsonify({'prediction': int(prediction)})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)