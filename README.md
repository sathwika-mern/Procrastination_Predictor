# Procrastination Risk Predictor 🚀

A full-stack Machine Learning web application designed to analyze study habits and predict a user's "Procrastination Risk Score." This mini-project integrates a dynamic front-end dashboard with a Python backend, utilizing a custom-trained Scikit-Learn model and a MySQL database to track user productivity over time.

## ✨ Features
* **Machine Learning Engine:** Predicts procrastination risk based on Work Completed (%), Attendance (%), and Previous Task Time (Hours) using a trained Linear Regression model.
* **Interactive Dashboard:** Clean, dark-mode UI that takes user inputs and displays real-time color-coded risk alerts.
* **History & Analytics Page:** Fetches past predictions from a relational database and visualizes the user's procrastination trendline using Chart.js.
* **Production-Ready ML Pipeline:** Uses a separate training script to compile the dataset into a `.pkl` (Pickle) file, drastically reducing server load times.

## 🛠️ Tech Stack
* **Front-End:** HTML5, CSS3, Vanilla JavaScript, Chart.js
* **Back-End:** Python, Flask API
* **Machine Learning:** Scikit-Learn, Pandas, Joblib
* **Database:** MySQL Server

## 📂 Project Structure
```text
procrastination_app/
│
├── app.py                 # Main Flask server and API endpoints
├── train_model.py         # Script to train the ML model and generate the .pkl file
├── dataset.csv            # Training data for the Machine Learning model
├── model.pkl              # Compiled ML brain (Generated automatically)
│
├── project_1.html         # Main input dashboard
├── history.html           # Analytics and trendline page
├── project_1.css          # Stylesheet for all HTML pages
└── project_1.js           # Front-end logic and API fetch requests