"""
Post request to create new patient, client sends name, city, age, weight, height to endpoint
bmi and verdict are be calculated
then added to our database i.e. json file (for project demo)
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
import json

# create fastapi object
app = FastAPI()
        
# create Patient pydantic model
class Patient(BaseModel):
    
    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City where the patient is living')]
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient in mtrs')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kgs')]

    
# add bmi calculation and verdict using computed fields
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/self.height**2,2)
        return bmi
    
    # once the verdict gets trigger it will then trigger bmi then the bmi value is received.
    @computed_field
    @property
    def verdict(self) -> str:

        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'

# load data
def load_data():
    with open('patient.json', 'r') as f:
        data = json.load(f)

    return data

# save data
def save_data(data):
    with open('patient.json', 'w') as f:
        json.dump(data, f)

@app.get("/")
def hello():
    return {'message':'Patient Management System API'}

# create the endpoint
@app.post('/create')
def create_patient(patient: Patient):
    
    # load existing data
    data = load_data()
    
    # check if the patient id already exist or not
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exist')
    
    # add the new patient to database(json file)
    
    # We need to covert the received client information to dictionaty so we use model_dump() to do it
    # since our patient record is store in patient_id : value format, we exclude patient id from our value(received data) and make the patient id our key
    
    data[patient.id] = patient.model_dump(exclude= ['id'])
    
    # save into json file
    save_data(data)
    
    # Now to inform the client the new patient is created, we import JSONResponse from fastapi.responses
    return JSONResponse(status_code=201, content={'message':'patient created successfully'})