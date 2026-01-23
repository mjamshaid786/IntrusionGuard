import pandas as pd
import numpy as np
import os
import joblib
from sklearn.ensemble import IsolationForest

# --- PATHS ---
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
merged_file = os.path.join(project_root, 'data', 'cicids2017_merged.csv')
model_save_path = os.path.join(project_root, 'models', 'detective_if_model.joblib')

def train_detective():
    print("Step 1: Loading data for the Detective...")
    # We only need a portion of data to learn 'Normal' behavior
    df = pd.read_csv(merged_file, nrows=500000, low_memory=False) 

    print("Step 2: Preparing data...")
    df.columns = df.columns.str.strip()
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.dropna(inplace=True)

    # The Detective only studies 'Benign' (Safe) data 
    # so it knows exactly what 'Normal' looks like.
    normal_data = df[df['Label'] == 'BENIGN'].drop('Label', axis=1)

    print(f"Step 3: Detective is studying {len(normal_data)} normal connections...")
    # contamination=0.01 means we assume 1% of the data might be noise
    model = IsolationForest(contamination=0.01, random_state=42, n_jobs=-1)
    
    model.fit(normal_data)

    print("Step 4: Saving the Detective Brain...")
    joblib.dump(model, model_save_path)
    print(f"✅ DONE! Detective saved at: {model_save_path}")

if __name__ == "__main__":
    train_detective()