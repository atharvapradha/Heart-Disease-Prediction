import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

def main():
    print("Setting up Kaggle API token...")
    os.environ['KAGGLE_API_TOKEN'] = "KGAT_dedaa91f2dec5ca45659efc503fa51f0"
    
    print("Downloading dataset from Kaggle...")
    import kaggle
    kaggle.api.authenticate()
    kaggle.api.dataset_download_files(
        'johnsmith88/heart-disease-dataset', 
        path='.', 
        unzip=True
    )
    
    print("Dataset downloaded successfully.")
    
    # Load the dataset
    df = pd.read_csv("heart.csv")
    
    # Define features and target based on new column names
    X = df.drop(columns=['target'])
    y = df['target']
    
    # Train test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    print(f"Model trained! Accuracy on test set: {acc * 100:.2f}%")
    
    # Save model and column names
    print("Saving model and feature names...")
    joblib.dump(model, "model.pkl")
    joblib.dump(list(X.columns), "features.pkl")
    print("Saved as model.pkl and features.pkl")

if __name__ == "__main__":
    main()
