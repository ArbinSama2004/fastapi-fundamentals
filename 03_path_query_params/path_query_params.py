from fastapi import FastAPI
import json

app = FastAPI()

# to load patient.json
def load_data():
    with open('patient.json', 'r') as f:
        data = json.load(f)    
    return data
    
@app.get('/')
def root() -> dict:
    return {'message': 'Patient Management System API'}

# create view endpoint
@app.get('/view')
def view():
    data = load_data()
    return data

# create endpoint using path parameter, hit this endpoint with patient id
@app.get('/patient/{patient_id}')
def view_patient(patient_id):
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    else:
        return {'error':'patient not foundx'}