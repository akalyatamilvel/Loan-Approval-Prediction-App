import streamlit as st
import requests
import json

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="Loan Approval Predictor",
    page_icon="💸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        body {
            background-color: #0E1117;
            color: #FAFAFA;
        }
        .main {
            background-color: #0E1117;
        }
        h1 {
            text-align: center;
            color: #00FFB3;
            font-family: 'Trebuchet MS', sans-serif;
        }
        h3 {
            color: #00FFB3;
        }
        .stButton>button {
            background: linear-gradient(90deg, #00FFB3, #00A3FF);
            color: black;
            font-weight: bold;
            border-radius: 8px;
            padding: 0.7em 1.3em;
            border: none;
        }
        .stButton>button:hover {
            background: linear-gradient(90deg, #00A3FF, #00FFB3);
            color: white;
        }
        footer {
            text-align: center;
            color: #999;
            margin-top: 40px;
            font-size: 14px;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1>Loan Approval Prediction System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#C0C0C0;'>Predict whether a loan will be <b>Fully Paid</b> or <b>Charged Off</b></p>", unsafe_allow_html=True)
st.markdown("---")

with st.form("loan_form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input("Age", min_value=18, max_value=100)
        income = st.number_input("Annual Income", min_value=0.0, step=1000.0)
        loan_amnt = st.number_input("Loan Amount", min_value=0.0, step=1000.0)
        term = st.selectbox("Term", ["36 months", "60 months"])
        int_rate = st.number_input("Interest Rate (%)", min_value=0.0)
        issue_d = st.text_input("Issue Date (e.g., Jan-2018)")
        installment = st.number_input("Installment", min_value=0.0, step=1.0)
        grade = st.selectbox("Grade", ["A", "B", "C", "D", "E", "F", "G"])
        sub_grade = st.text_input("Sub Grade")

    with col2:
        emp_title = st.text_input("Employment Title")
        emp_length = st.text_input("Employment Length")
        home_ownership = st.selectbox("Home Ownership", ["RENT", "OWN", "MORTGAGE", "OTHER"])
        annual_inc = st.number_input("Annual Income (Verified)", min_value=0.0)
        verification_status = st.selectbox("Verification Status", ["Verified", "Source Verified", "Not Verified"])
        purpose = st.selectbox("Purpose", ["debt_consolidation", "credit_card", "home_improvement", "major_purchase", "small_business", "car", "wedding", "medical", "moving", "vacation", "house", "renewable_energy", "educational", "other"])
        title = st.selectbox("Title", ["Debt consolidation", "Credit card refinancing", "Home improvement", "Major purchase", "Small business", "Car financing", "Wedding expenses", "Medical bills", "Moving expenses", "Vacation", "House purchase", "Renewable energy project", "Educational expenses", "Other"])

    with col3:
        dti = st.number_input("DTI", min_value=0.0)
        revol_bal = st.number_input("Revolving Balance", min_value=0.0)
        revol_util = st.number_input("Revolving Utilization (%)", min_value=0.0)
        total_acc = st.number_input("Total Accounts", min_value=0, step=1)
        application_type = st.text_input("Application Type")
        mort_acc = st.number_input("Mortgage Accounts", min_value=0.0)
        pub_rec_bankruptcies = st.number_input("Public Record Bankruptcies", min_value=0, step=1)
        address = st.text_input("Address")
        open_acc = st.number_input("Open Accounts", min_value=0, max_value=100, step=1)
        pub_rec = st.number_input("Public Records", min_value=0, max_value=100, step=1)
        initial_list_status = st.selectbox("Initial List Status", ["w", "f"])
        earliest_cr_line = st.text_input("Earliest Credit Line (e.g., Jan-1985)")

    st.markdown("---")
    submit = st.form_submit_button("🔮 Predict Now")

if submit:
    input_data = {
        "loan_amnt": str(loan_amnt),
        "term": term,
        "int_rate": str(int_rate),
        "installment": str(installment),
        "grade": grade,
        "sub_grade": sub_grade,
        "emp_title": emp_title,
        "emp_length": emp_length,
        "home_ownership": home_ownership,
        "annual_inc": str(annual_inc),
        "verification_status": verification_status,
        "issue_d": issue_d,
        "purpose": purpose,
        "title": title,
        "dti": str(dti),
        "open_acc": str(open_acc),
        "pub_rec": str(pub_rec),
        "revol_bal": str(revol_bal),
        "revol_util": str(revol_util),
        "total_acc": str(total_acc),
        "initial_list_status": initial_list_status,
        "application_type": application_type,
        "mort_acc": str(mort_acc),
        "pub_rec_bankruptcies": str(pub_rec_bankruptcies),
        "address": address,
        "earliest_cr_line": earliest_cr_line,
    }

    try:
        with st.spinner("🔍 Analyzing applicant data..."):
            response = requests.post(API_URL, json=input_data)

        if response.status_code == 200:
            result = response.json()
            scores = result["prediction"][0]["scores"]
            classes = result["prediction"][0]["classes"]
            predicted_class = classes[scores.index(max(scores))]
            confidence = max(scores) * 100

            color = "#00b050" if predicted_class == "Fully Paid" else "#ff4d4d"
            emoji = "✅" if predicted_class == "Fully Paid" else "⚠️"

            st.markdown(
                f"""
                <div style="
                    background-color:{color};
                    padding:25px;
                    border-radius:12px;
                    text-align:center;
                    font-size:26px;
                    font-weight:bold;
                    color:white;
                    width:100%;
                    border:3px solid white;
                    box-shadow:0px 0px 15px {color};
                ">
                {emoji} Prediction: {predicted_class}<br>
                Confidence: {confidence:.2f}%
                </div>
                """,
                unsafe_allow_html=True
            )

            st.progress(confidence / 100)
            st.json(result)

        else:
            st.error("⚠️ API returned an unexpected response. Please check FastAPI service.")

    except Exception as e:
        st.error(f"🚫 Connection error: {e}")

st.markdown("""
    <footer>
         Built with <b>Google Cloud Vertex AI</b> | Backend: FastAPI | Frontend: Streamlit
    </footer>
""", unsafe_allow_html=True)
