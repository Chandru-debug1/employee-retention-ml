# 🚀 Employee Retention Prediction System

Production-grade Machine Learning system for predicting employee attrition risk using a modular ML architecture, FastAPI backend, and Streamlit frontend.

---

## 📌 Problem Statement

Employee attrition significantly impacts organizational performance, hiring costs, and operational continuity.

This system predicts:

- ✅ **Employee Will Stay**
- ❌ **Employee Will Leave**

The output is business-ready and optimized for HR decision-making.

---

## 🏗 System Architecture


User (Streamlit UI)
│
▼
FastAPI Backend (REST API)
│
▼
ML Pipeline (Preprocessing + Model)
│
▼
Business Decision Output


### Technology Stack

| Layer | Technology |
|--------|------------|
| Frontend | Streamlit |
| Backend | FastAPI |
| ML | Scikit-learn |
| Validation | Pydantic |
| DevOps | Git |
| Environment | Python 3.10+ |

---

## 🧠 Machine Learning Overview

### Model
Gradient Boosting Classifier

### Preprocessing Pipeline
- ColumnTransformer
- StandardScaler (Numerical features)
- OneHotEncoder (Categorical features)
- Integrated sklearn Pipeline

### Output
- Probability of attrition
- Final business classification:
  - Employee Will Leave
  - Employee Will Stay

---

## 📂 Project Structure

employee-retention-ml/
│
├── src/ # Application source code
│ └── employee_retention/
│ ├── api/ # FastAPI backend
│ │ ├── main.py
│ │ ├── schemas.py
│ │ └── routes.py
│ │
│ ├── ml/ # Machine Learning logic
│ │ ├── pipeline.py
│ │ ├── train.py
│ │ └── inference.py
│ │
│ ├── core/ # Configuration & logging
│ │ ├── config.py
│ │ └── logging.py
│ │
│ └── init.py
│
├── streamlit_app/ # Frontend application
│ └── app.py
│
├── models/ # Saved model artifacts
│ └── model_v1.pkl
│
├── data/ # Dataset
│ └── aug_train.csv
│
├── tests/ # Unit tests
│ └── test_api.py
│
├── .github/
│ └── workflows/
│ └── ci.yml
│
├── requirements.txt
├── .gitignore
├── README.md
└── LICENSE


---

## 🧠 Structure Explanation

- **src/** → Industry-standard source directory pattern  
- **api/** → REST API backend (FastAPI)  
- **ml/** → Model training and inference logic  
- **core/** → Configuration and logging utilities  
- **streamlit_app/** → Frontend interface  
- **models/** → Saved trained models  
- **data/** → Training dataset  
- **tests/** → Unit tests (scalable architecture)  
- **.github/workflows/** → CI/CD automation 


---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/<your-username>/employee-retention-ml.git
cd employee-retention-ml
2️⃣ Create Virtual Environment
python -m venv venv

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
🏋️ Model Training

Train the ML pipeline:

python -m app.ml.train

This will:

Load dataset

Train model

Save artifact to:

models/model_v1.pkl
🚀 Running the Application
Start FastAPI Backend
uvicorn app.api.main:app --reload

API Endpoint:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs
Start Streamlit Frontend

Open a new terminal:

streamlit run streamlit_app/app.py

UI:

http://localhost:8501
📊 Sample API Response
{
  "prediction": "Employee Will Leave",
  "probability": 0.78
}
🔐 Validation & Error Handling

Strong input validation via Pydantic

Controlled HTTP exceptions

Safe model loading

Structured logging

Separation of concerns

🛠 Production Engineering Practices

✔ Modular architecture
✔ Clear separation of ML and API layers
✔ Reproducible training pipeline
✔ Model versioning
✔ Config management
✔ Error handling
✔ Clean code principles

📈 Business Impact

This system enables:

Proactive retention strategies

Risk segmentation

Workforce planning

Talent management optimization

🚀 Future Improvements

Docker containerization

CI/CD pipeline integration

Model monitoring

SHAP explainability

Deployment to AWS / Azure / Render

Authentication layer

Database logging

👨‍💻 Author

Your Name
Chandru M
Machine Learning Engineer
