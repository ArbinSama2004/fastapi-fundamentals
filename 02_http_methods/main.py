"""
HTTP, Retrieve method to get patient record, when the /view endpoint is hit, then patient record is returned as response
"""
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
