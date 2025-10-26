from fastapi import FastAPI
from pydantic import BaseModel
from google.cloud import aiplatform
import os
import traceback

app = FastAPI()

os.environ["GOOGLE_CLOUD_PROJECT"] = "loan-approval-cnai"
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\Akalya\loan-approval-app\loan-approval-cnai-123abc456def.json"

ENDPOINT_ID = "3557916273390125056"
REGION = "us-east1"

class LoanData(BaseModel):
    loan_amnt: str
    term: str
    int_rate: str
    installment: str
    grade: str
    sub_grade: str
    emp_title: str
    emp_length: str
    home_ownership: str
    annual_inc: str
    verification_status: str
    issue_d: str
    purpose: str
    title: str
    dti: str
    earliest_cr_line: str
    open_acc: str
    pub_rec: str
    revol_bal: str
    revol_util: str
    total_acc: str
    initial_list_status: str
    application_type: str
    mort_acc: str
    pub_rec_bankruptcies: str
    address: str
      


@app.post("/predict")
def predict(data: LoanData):
    try:
        aiplatform.init(project=os.environ["GOOGLE_CLOUD_PROJECT"], location=REGION)
        endpoint = aiplatform.Endpoint(
            endpoint_name=f"projects/{os.environ['GOOGLE_CLOUD_PROJECT']}/locations/{REGION}/endpoints/{ENDPOINT_ID}"
        )

        instance = instance = {
            "loan_amnt": data.loan_amnt,
            "term": data.term,
            "int_rate": data.int_rate,
            "installment": data.installment,
            "grade": data.grade,
            "sub_grade": data.sub_grade,
            "emp_title": data.emp_title,
            "emp_length": data.emp_length,
            "home_ownership": data.home_ownership,
            "annual_inc": data.annual_inc,
            "verification_status": data.verification_status,
            "issue_d": data.issue_d,
            "purpose": data.purpose,
            "title": data.title,
            "dti": data.dti,
            "earliest_cr_line": data.earliest_cr_line,
            "open_acc": data.open_acc,
            "pub_rec": data.pub_rec,
            "revol_bal": data.revol_bal,
            "revol_util": data.revol_util,
            "total_acc": data.total_acc,
            "initial_list_status": data.initial_list_status,
            "application_type": data.application_type,
            "mort_acc": data.mort_acc,
            "pub_rec_bankruptcies": data.pub_rec_bankruptcies,
            "address": data.address
        }

        prediction = endpoint.predict([instance])

        return {"prediction": prediction.predictions}

    except Exception as e:
        traceback.print_exc()  
        return {"error": str(e)}
