from flask import Flask, request, jsonify
from flask_cors import CORS
import xgboost as xgb
import pandas as pd
import joblib
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# Load model and scaler (generated from training script)
model = joblib.load('delay_risk_model.pkl')
scaler = joblib.load('scaler.pkl')

# Feature order must match training
FEATURES = ['team_size', 'workload_hours', 'complexity_score', 'deadline_gap', 
            'past_delay', 'workload_per_person']

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "model": "delay_risk_v1"})

@app.route('/predict', methods=['POST'])
def predict_delay_risk():
    try:
        data = request.get_json()
        
        # Extract and validate inputs
        project = {
            'team_size': float(data['team_size']),
            'workload_hours': float(data['workload_hours']),
            'complexity_score': float(data['complexity_score']),
            'deadline_gap': float(data['deadline_gap']),
            'past_delay': int(data['past_delay'])
        }
        
        # Calculate derived feature (must match training)
        project['workload_per_person'] = project['workload_hours'] / project['team_size']
        
        # Prepare feature vector
        X = pd.DataFrame([project])[FEATURES]
        X_scaled = scaler.transform(X)
        
        # Predict probability
        risk_prob = float(model.predict_proba(X_scaled)[0, 1] * 100)
        
        # Risk classification
        risk_level = "LOW" if risk_prob < 30 else "MEDIUM" if risk_prob < 70 else "HIGH"
        
        response = {
            "risk_score": round(risk_prob, 1),
            "risk_level": risk_level,
            "risk_percent": f"{risk_prob:.1f}%",
            "recommendations": []
        }
        
        # Actionable recommendations
        if project['workload_per_person'] > 35:
            response["recommendations"].append("Add team members (overload detected)")
        if project['deadline_gap'] < 7:
            response["recommendations"].append("Extend deadline or prioritize")
        if project['complexity_score'] > 7:
            response["recommendations"].append("Assign senior developers")
            
        return jsonify(response)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/predict_batch', methods=['POST'])
def predict_batch():
    try:
        data = request.get_json()
        projects = data['projects']
        
        results = []
        for proj in projects:
            project = {
                'team_size': float(proj['team_size']),
                'workload_hours': float(proj['workload_hours']),
                'complexity_score': float(proj['complexity_score']),
                'deadline_gap': float(proj['deadline_gap']),
                'past_delay': int(proj['past_delay'])
            }
            project['workload_per_person'] = project['workload_hours'] / project['team_size']
            
            X = pd.DataFrame([project])[FEATURES]
            X_scaled = scaler.transform(X)
            risk_prob = model.predict_proba(X_scaled)[0, 1] * 100
            
            results.append({
                "risk_score": round(risk_prob, 1),
                "risk_level": "HIGH" if risk_prob >= 70 else "MEDIUM" if risk_prob >= 30 else "LOW"
            })
        
        return jsonify({"projects": results})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
