# Active Session Hijacking Protection via Keystroke Biometrics

## Project Overview
This project addresses the **"Post-Login Security Gap"** in web applications. While passwords and MFA secure the initial entry, they do not prevent an active session from being hijacked. 

This system implements **Continuous Authentication** by analyzing the user's unique typing rhythm ("Typing DNA") using Machine Learning. If a behavioral anomaly is detected (e.g., a different person starts typing), the system triggers an automatic UI lockdown.

## Features
* **Real-time Probe:** JavaScript-based capture of Dwell and Flight timings.
* **ML Inference Engine:** Random Forest Classifier achieving **96% accuracy**.
* **Zero-Trust Logic:** Constant verification of identity without interrupting user workflow.
* **Active Defense:** Immediate session termination and "Access Denied" redirection upon anomaly detection.

## Methodology
The system extracts temporal features from keystroke events:
1. **Dwell Time:** The duration a key is held ($T_{up} - T_{down}$).
2. **Flight Time:** The interval between consecutive keys ($T_{down2} - T_{up1}$).
3. **Vectorization:** Data is processed in 10-keystroke sliding windows using Mean and Standard Deviation to capture rhythmic patterns.

## Tech Stack
* **Frontend:** HTML5, CSS3, JavaScript (ES6)
* **Backend:** Python 3.9+, Flask API
* **Machine Learning:** Scikit-Learn, Pandas, NumPy
* **Data Visualization:** Matplotlib (Confusion Matrix)

## Repository Structure
* `app.py`: The Flask backend handling API requests and ML inference.
* `preprocess.py`: Logic for converting raw timings into statistical feature vectors.
* `script.js`: Frontend logic for capturing timestamps and triggering lockdowns.
* `data/`: Contains `data.csv` (raw logs) and `features_ready.csv` (engineered dataset).
* `model/`: The serialized `.pkl` file for the trained Random Forest model.

## Results
The model was evaluated against multiple classifiers:
| Model | Accuracy | Precision |
| :--- | :--- | :--- |
| **Random Forest** | **96%** | **97%** |
| SVM | 89% | 90% |
| Logistic Regression | 84% | 85% |

## Conclusion
By utilizing behavioral biometrics, this project provides a non-intrusive yet highly secure secondary layer of defense, successfully mitigating the risk of unauthorized session takeovers.
