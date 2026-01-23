import pandas as pd
import numpy as np
import os
import joblib  # This is to 'save' the brain
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# --- FIND THE DATA ---
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
merged_file = os.path.join(project_root, 'data', 'cicids2017_merged.csv')
model_save_path = os.path.join(project_root, 'models', 'expert_rf_model.joblib')

def train_brain():
    print("Step 1: Loading the giant dataset... (This takes a moment)")
    df = pd.read_csv(merged_file, low_memory=False)

    # Step 2: Cleaning the Data (The 'Child' explanation: Removing the trash)
    print("Step 2: Cleaning data...")
    # Remove extra spaces in column names
    df.columns = df.columns.str.strip()
    # Replace Infinity with NaN, then drop all NaN rows
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.dropna(inplace=True)

    # Step 3: Splitting the 'Questions' from the 'Answers'
    # X = Features (Packet size, speed, etc.)
    # y = Label (Benign, DDoS, etc.)
    X = df.drop('Label', axis=1)
    y = df['Label']

    # Step 4: The Study Guide & The Final Exam
    # We use 20% of data for the 'Final Exam'
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Step 3: Training the 100 Experts (Random Forest)...")
    # n_estimators=100 means 100 trees. random_state=42 keeps it consistent.
    model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1) 
    # n_jobs=-1 tells your computer to use ALL its 'brain power' (CPU cores)
    
    model.fit(X_train, y_train)

    # Step 5: Taking the Final Exam
    print("Step 4: Testing the brain...")
    predictions = model.predict(X_test)
    print(f"Accuracy Score: {accuracy_score(y_test, predictions) * 100:.2f}%")
    
    # Step 6: Saving the Brain to a file
    print("Step 5: Saving the model so we don't have to train it again...")
    if not os.path.exists(os.path.dirname(model_save_path)):
        os.makedirs(os.path.dirname(model_save_path))
    
    joblib.dump(model, model_save_path)
    print(f"✅ DONE! Model saved at: {model_save_path}")

if __name__ == "__main__":
    train_brain()