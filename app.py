from flask import Flask, request, jsonify, render_template
import numpy as np
from sklearn.linear_model import LinearRegression
import mysql.connector
import pandas as pd  

app = Flask(__name__, static_folder='.', static_url_path='', template_folder='.')

print("Loading dataset and training model...")
try:
 
    df = pd.read_csv('dataset.csv')
    
  
    X_train = df[['work_percent', 'attendance', 'prev_time']].values
    y_train = df['risk_score'].values
    

    model = LinearRegression()
    model.fit(X_train, y_train)
    print("Model successfully trained on CSV data!")
    
except Exception as e:
    print(f"⚠️ CSV Error: {e}")
    print("Make sure 'dataset.csv' is saved in the exact same folder!")
   
    X_train = np.array([[90, 95, 2.0], [40, 85, 5.5]])
    y_train = np.array([10, 45])
    model = LinearRegression()
    model.fit(X_train, y_train)



def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="admin",
        password="Admin@12345!",  
        database="procrastination_db"
    )



@app.route('/')
def home():
    return render_template('project_1.html') 

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    
   
    work_percent = float(data['workPercent'])
    attendance = float(data['attendance'])
    prev_time = float(data['prevTime'])
    
   
    features = np.array([[work_percent, attendance, prev_time]])
    prediction = model.predict(features)[0]
    risk_score = max(0, min(100, int(prediction)))
    
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        sql = """INSERT INTO predictions 
                 (work_percent, attendance_percent, prev_time, risk_score) 
                 VALUES (%s, %s, %s, %s)"""
        values = (work_percent, attendance, prev_time, risk_score)
        
        cursor.execute(sql, values)
        conn.commit()  
        
        cursor.close()
        conn.close()
        print("Successfully saved to MySQL database!")
        
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
    return jsonify({'risk_score': risk_score})

@app.route('/history')
def history():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True) 
        
        
        cursor.execute("SELECT * FROM predictions ORDER BY created_at DESC")
        records = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
       
        return render_template('history.html', records=records)
    except Exception as e:
        print(f"History Page Error: {e}")
        return f"An error occurred loading the history: {e}"

if __name__ == '__main__':
    app.run(debug=True)
