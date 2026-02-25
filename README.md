🚀 Employee Retention Prediction System

A production-grade Machine Learning system that predicts whether an employee is likely to stay or leave, built using:

🧠 Scikit-learn ML Pipeline

⚡ FastAPI (Backend API)

🎨 Streamlit (Frontend UI)

🏗 Modular Production Architecture

📌 Project Overview

Employee attrition significantly impacts organizational performance and costs.
This system predicts:

✅ Employee Will Stay
❌ Employee Will Leave

The solution is built with production-ready architecture and follows ML engineering best practices.

🏗 Architecture Overview
Streamlit UI  →  FastAPI Backend  →  ML Model Pipeline  →  Prediction

Streamlit handles user interaction

FastAPI serves predictions

Scikit-learn pipeline performs preprocessing + inference

Model outputs business-friendly decision

📂 Project Structure
employee_retention/
│
├── app/
│   ├── api/
│   │   ├── main.py
│   │   ├── schemas.py
│   │   └── model_loader.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── logging_config.py
│   │
│   ├── ml/
│   │   ├── pipeline.py
│   │   └── train.py
│   │
│   └── __init__.py
│
├── streamlit_app/
│   └── app.py
│
├── models/
│   └── model_v1.pkl
│
├── data/
│   └── aug_train.csv
│
├── requirements.txt
└── README.md
🧠 Machine Learning Details
Model Used:

Gradient Boosting Classifier

Pipeline:

ColumnTransformer

StandardScaler (Numerical Features)

OneHotEncoder (Categorical Features)

Gradient Boosting Model

Output:

Probability of leaving

Business decision:

Employee Will Leave

Employee Will Stay

📊 Business Output Example
{
  "prediction": "Employee Will Leave",
  "probability": 0.82
}
⚙️ Installation Guide
1️⃣ Clone Repository
git clone https://github.com/yourusername/employee_retention.git
cd employee_retention
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
🏋️ Train the Model
python -m app.ml.train

Model will be saved in:

models/model_v1.pkl
🚀 Run the Application
Start FastAPI Backend
uvicorn app.api.main:app --reload

API available at:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs
Start Streamlit Frontend

Open a new terminal:

streamlit run streamlit_app/app.py

Frontend available at:

http://localhost:8501
🛡 Production Features

✔ Modular architecture
✔ Strong input validation (Pydantic)
✔ Logging support
✔ Versioned model artifacts
✔ Separation of ML and API layers
✔ Clean business output
✔ Deployment-ready structure

🔐 Error Handling

API returns controlled HTTP errors

Streamlit handles connection failures

Invalid inputs are validated automatically

📈 Future Enhancements

Docker containerization

CI/CD integration

SHAP explainability

Model monitoring

Cloud deployment (AWS / Render / Azure)

Database logging

🏆 Why This Project Stands Out

This is not just a notebook model.

It demonstrates:

ML Engineering

API Development

Frontend Integration

Production Architecture

Error Handling

Clean Code Practices

👨‍💻 Author

Your Name
Machine Learning Engineer