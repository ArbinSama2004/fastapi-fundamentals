"""
PUT HTTP method to udpate patient informaiton,
new pydantic model is created making the fields not required

And add delete endpoint for client/user to delete patient information from database i.e. json file
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

# fastapi object
app = FastAPI()
        
# Patient pydantic model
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
        
#  New pydantic model to update patient information, such that all the fields are optional
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None, description='Name of the patient')]
    city: Annotated[Optional[str], Field(default=None, description='City where the patient is living')]
    age: Annotated[Optional[int], Field(default= None, gt=0, lt=120, description='Age of the patient')]
    gender: Annotated[Optional[Literal['male', 'female', 'others']], Field(default=None, description='Gender of the patient')]
    height: Annotated[Optional[float], Field(default=None, gt=0, description='Height of the patient in mtrs')]
    weight: Annotated[Optional[float], Field(default=None, gt=0, description='Weight of the patient in kgs')]
    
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

# create endpoint
@app.post('/create')
def create_patient(patient: Patient):
    
    # load existing data
    data = load_data()
    
    # check if the patient id already exist or not
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exist')

    # We need to covert the received client information to dictionaty so we use model_dump() to do it
    # since our patient record is store in patient_id : value format, 
    # we exclude patient id from our value(received data) and make the patient id our key
    data[patient.id] = patient.model_dump(exclude= ['id'])
    
    # save into json file
    save_data(data)
    
    # Now to inform the client the new patient is created, we import JSONResponse from fastapi.responses
    return JSONResponse(status_code=201, content={'message':'patient created successfully'})

# update endpoint
@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_udpate: PatientUpdate):
    
    # load data, also the json gets converted into Python Dictionary
    data = load_data()
    
    # check patient exist
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    # if patient exist, retrieve it, type of existing_patient_info is python dictionary, consists all fields
    existing_patient_info = data[patient_id]
    
    # exclude_unset=True to exclude fields that have not been explicitly set, contains only the received fields from client
    updated_patient_info = patient_udpate.model_dump(exclude_unset=True)
    
    # update the info in existing_patient_info
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value
    
    # Now, the tricky part, we dont have bmi and verdict, if the weight or height gets, changed we need to recalcualte bmi and verdict
    # for that we need to pass updated existing_patient_info, to our Patient pydantic model, which will calculate bmi and verdict
    # then convert the pydantic object {containing all information with updated bmi and verdict} into dict
    # flow: existing_patient_info -> pydantic model -> pydantic object {updated bmi + verdict} -> dict
    
    # existing_patient_info does not have patient id so,
    existing_patient_info['id'] = patient_id
    
    # pass existing_patient_info into pydantic mode
    patient_pydantic_object = Patient(**existing_patient_info)
    
    # convert our pydantic object back to dictionary, since it will contain id as well we have to exclude it
    existing_patient_info = patient_pydantic_object.model_dump(exclude='id')
    
    # add the converted dictonary to data
    data[patient_id] = existing_patient_info
    
    # save the data
    save_data(data)
    
    return JSONResponse(status_code=200, content={'message':'patient updated successfully'})

# create delete endpoint
@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    
    # load data
    data = load_data()
    
    # check if the patient exists
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='patient not found')
    
    # delete patient
    del data[patient_id]
    
    # save the data
    save_data(data)
    
    return JSONResponse(status_code=200, content={"message": f"Patient {patient_id} deleted successfully"})
    