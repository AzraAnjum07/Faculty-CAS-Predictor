# 🚀 Faculty CAS Predictor

"Automated System for Career Advancement of the Faculties of Higher Education"
An ML web tool to predict academic promotion eligibility.

### 🧠 The Workflow
- **Model:** Decision Tree Classifier (Scikit-Learn).
- **Processing:** 70/30 Train-Test Split to ensure the model isn't just "memorizing" but actually learning.
- **Backend:** Flask (Python).
- **Data:** 300 records with 5% noise for realistic predictions.

### 🛠️ How to Run
1. **Install Libs:** `pip install -r requirements.txt`
2. **Setup Data:** `python generate_data.py`
3. **Start App:** `python app.py`
4. **Visit:** `http://127.0.0.1:5000`

### 📊 Performance
- **Accuracy:** ~92% | **F1 Score:** ~0.90