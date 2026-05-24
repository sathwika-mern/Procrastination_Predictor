import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

print("--- Procrastination Model Training ---")

try:
    print("1. Loading dataset from 'dataset.csv'...")
    df = pd.read_csv('dataset.csv')

    
    X = df[['work_percent', 'attendance', 'prev_time']].values
    y = df['risk_score'].values

    print("2. Splitting data into Training (80%) and Testing (20%)...")
   
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("3. Training the Machine Learning model...")
    model = LinearRegression()
    model.fit(X_train, y_train)

    print("4. Grading the model's accuracy...")
   
    predictions = model.predict(X_test)

  
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions) * 100 

    print(f"   📊 Model 'Accuracy' (R-squared): {r2:.2f}%")
    print(f"   🎯 Average Error: Off by roughly {mae:.2f} points")

    print("5. Saving the trained model to 'model.pkl'...")
    joblib.dump(model, 'model.pkl')
    
    print("✅ Success! The new brain is saved and ready for the Flask server.")

except FileNotFoundError:
    print("❌ Error: Could not find 'dataset.csv'. Make sure it is in the exact same folder!")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
