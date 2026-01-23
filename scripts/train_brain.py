import pandas as pd
from sklearn.model_selection import train_test_split

def prepare_for_training(file_path):
    # Load our cleaned data
    df = pd.read_csv(file_path)

    # 'X' is the "Questions" (The network features: packet size, speed, etc.)
    # We drop the 'Label' because that's the "Answer"
    X = df.drop('Label', axis=1)

    # 'y' is the "Answers" (Is it a hack or not?)
    y = df['Label']

    # Now we split! 
    # test_size=0.2 means 80% for studying, 20% for the exam.
    # random_state is like a 'seed' so we get the same results every time.
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print(f"Study Guide size: {len(X_train)} rows")
    print(f"Final Exam size: {len(X_test)} rows")

    return X_train, X_test, y_train, y_test

if __name__ == "__main__":
    # Once you have your data, you'll run this!
    print("Ready to split the data!")