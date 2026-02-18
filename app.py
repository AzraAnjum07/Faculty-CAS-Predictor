import sqlite3
import pandas as pd
import os
from flask import Flask, render_template, request
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score

app = Flask(__name__)

# Global variables for metrics
model_metrics = {"acc": 0, "f1": 0}

def train_model():
    csv_path = 'data/data.csv'
    if not os.path.exists(csv_path):
        print("WARNING: data.csv not found.")
        return None
    
    try:
        df = pd.read_csv(csv_path)
        X = df[['experience', 'publications', 'fdp', 'patents_filed', 'patents_granted', 'phd']]
        y = df['eligible']
        
        # TASK: 70% Training, 30% Testing
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42)
        
        model = DecisionTreeClassifier(max_depth=5)
        model.fit(X_train.values, y_train)
        
        # TASK: Evaluate using Test Set
        y_pred = model.predict(X_test.values)
        model_metrics["acc"] = accuracy_score(y_test, y_pred)
        model_metrics["f1"] = f1_score(y_test, y_pred)
        
        print(f"Model Trained. Accuracy: {model_metrics['acc']*100:.2f}%, F1: {model_metrics['f1']:.2f}")
        return model
    except Exception as e:
        print(f"Error: {e}")
        return None

clf = train_model()

def init_db():
    conn = sqlite3.connect('faculty.db')
    cursor = conn.cursor()
    # Updated table to store more details
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT, dept TEXT, exp INTEGER, pubs INTEGER, 
            patents_granted INTEGER, phd TEXT, status TEXT, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/evaluate", methods=["POST"])
def evaluate():
    name = request.form.get("name")
    dept = request.form.get("department")
    exp = int(request.form.get("experience") or 0)
    pubs = int(request.form.get("publications") or 0)
    fdp = int(request.form.get("fdp") or 0)
    p_filed = int(request.form.get("patents_filed") or 0)
    p_granted = int(request.form.get("patents_granted") or 0)
    phd_val = 1 if request.form.get("phd") == "Yes" else 0

    # ML PREDICTION
    if clf:
        prediction = clf.predict([[exp, pubs, fdp, p_filed, p_granted, phd_val]])
        eligible = bool(prediction[0])
    else:
        eligible = False

    status_text = "Eligible" if eligible else "Not Eligible"
    
    # Save to DB
    try:
        conn = sqlite3.connect('faculty.db')
        cursor = conn.cursor()
        cursor.execute('''INSERT INTO results (name, dept, exp, pubs, patents_granted, phd, status) 
                          VALUES (?, ?, ?, ?, ?, ?, ?)''', 
                       (name, dept, exp, pubs, p_granted, request.form.get("phd"), status_text))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"DB Error: {e}")

    return render_template("result.html", 
                           name=name, 
                           dept=dept, 
                           eligible=eligible, 
                           experience=exp,    
                           publications=pubs,    
                           acc=round(model_metrics["acc"] * 100, 2),
                           f1="{:.2f}".format(model_metrics["f1"]))

if __name__ == "__main__":
    app.run(debug=True)