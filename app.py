import joblib
import pandas as pd
import numpy as np
from flask import Flask, render_template, request
from flask_socketio import SocketIO
import random

app = Flask(__name__)
# Optimization: Enable 'threading' for better responsiveness during live sniffing
socketio = SocketIO(app, cors_allowed_origins="*")

# Load Models Once
expert_brain = joblib.load('models/expert_rf_model.joblib')
detective_brain = joblib.load('models/detective_if_model.joblib')

# Get the exact feature names the model expects
MODEL_FEATURES = expert_brain.feature_names_in_

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process_live', methods=['POST'])
def process_live():
    data = request.get_json()
    
    # Optimization: Rapidly convert list to NumPy then DataFrame
    # This is much faster than manual dictionary construction
    features_df = pd.DataFrame([data['features']], columns=MODEL_FEATURES)
    
    # Run Inference
    expert_pred = expert_brain.predict(features_df)[0]
    detective_pred = detective_brain.predict(features_df)[0]
    
    status = "Benign"
    if expert_pred != "BENIGN" or detective_pred == -1:
        status = "Attack"

    # Optimization: Ensure every key matches the index.html expectations
    socketio.emit('new_packet', {
        "ip": data['ip'],
        "port": data['port'],
        "protocol": data['protocol'], # Fixed: matches 'undefined' issue
        "status": status,
        "lat": random.uniform(-30, 50),
        "lng": random.uniform(-110, 130)
    })
    
    return {"status": "success"}, 200

if __name__ == '__main__':
    socketio.run(app, debug=False) # Turn off debug for performance