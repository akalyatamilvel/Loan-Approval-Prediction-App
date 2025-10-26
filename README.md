# 💸 Loan Approval Prediction App  
### 🔍 Machine Learning | ☁️ Google Cloud Vertex AI | ⚡ FastAPI | 🎨 Streamlit  

---

## 🧠 Project Overview  

This project predicts whether a loan will be **Fully Paid** or **Charged Off** using a **Machine Learning classification model** deployed on **Google Cloud Vertex AI**.  
The system integrates **FastAPI** as the backend API service and **Streamlit** as the frontend for real-time, interactive predictions.  

It showcases how **Explainable AI (XAI)** and **cloud-based ML deployment** can make financial decision systems more **transparent**, **accurate**, and **scalable**.

------------------------------------------------------------------------------------------------

## 🏗️ Architecture  
```text
+---------------------------+
|       User (Streamlit)    |
|  - Inputs loan details    |
|  - Gets predictions       |
+------------+--------------+
             |
             v
+---------------------------+
|       FastAPI Backend     |
|  - Validates user input   |
|  - Sends data to VertexAI |
|  - Returns predictions    |
+------------+--------------+
             |
             v
+---------------------------+
|   Google Cloud Vertex AI  |
|  - Deployed ML model      |
|  - Predicts loan outcome  |
+---------------------------+
 ```

------------------------------------------------------------------------------------------------
## 🚀Features
✅ Deployed Machine Learning Model using Vertex AI

✅ FastAPI Integration for RESTful communication

✅ Interactive Streamlit UI for real-time prediction

✅ Explainable AI (XAI) metrics (ROC-AUC, F1-score, etc.)

✅ Beautiful Dark UI themes

✅ Cloud-scalable, production-ready design

------------------------------------------------------------------------------------------------
## 🧩 Tech Stack
Frontend         -           	Streamlit

Backend	         -             FastAPI

ML Platform	      -            Google Cloud Vertex AI

Language	       -             Python 3.11

Version Control      -        	Git + GitHub

------------------------------------------------------------------------------------------------
## ⚙️ Setup & Installation
1️⃣ Clone this repository

git clone https://github.com/akalyatamilvel/Loan-Approval-Prediction-App.git

cd Loan-Approval-Prediction-App


2️⃣ Create a virtual environment

python -m venv venv

source venv/bin/activate      # For Linux/Mac

venv\Scripts\activate         # For Windows


3️⃣ Install dependencies

pip install -r requirements.txt


4️⃣ Run the FastAPI backend

uvicorn main:app --reload


5️⃣ Run the Streamlit frontend

streamlit run app.py


Then open your browser at http://localhost:8501  🌐

------------------------------------------------------------------------------------------------
## 🧾 Sample Prediction Output

"prediction": {

  "scores": [0.944, 0.056],
  
  "classes": ["Fully Paid", "Charged Off"]
  
}


✅ If confidence > 50% → “Fully Paid” (Green box)

⚠️ If confidence < 50% → “Charged Off” (Red box)

------------------------------------------------------------------------------------------------
## 📊 Model Performance (from Vertex AI)

PR AUC	    -          0.961

ROC AUC	      -        0.959

Log Loss	    -        0.253

Micro-average F1	-    0.889

Macro-average F1	  -  0.778

Precision	    -        89%

Recall	    -          89%

Accuracy     -         89%

------------------------------------------------------------------------------------------------
## ☁️ Deployment Possibilities

🧩 Google Cloud Run → Deploy FastAPI backend Deploy 

🖥️ Streamlit Cloud or Hugging Face Spaces → Host Streamlit UI

🌍 Combine via public API endpoint for global access 


------------------------------------------------------------------------------------------------

## 🧑‍💻 Author
#### Akalya Tamilvel Senbakam

📧 akalyatamilvel@gmail.com

🎓 Department of Computer Science and Engineering

🏫 SRM Institute of Science and Technology


------------------------------------------------------------------------------------------------

