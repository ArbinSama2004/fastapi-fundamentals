from pydantic import BaseModel

# Step1: create pydantic class
class Patient(BaseModel):
    
    name: str
    age: int

# function that need validation
def insert_patient_data(patient: Patient):
    
    print(patient.name)
    print(patient.age)
    print('Patient data inserted successfully')
    
# raw input for object creation
patient_info = {'name':'arbin', 'age':22}

# Step2: create instance i.e. pydantic object# Step2: create instance i.e. pydantic object with raw input
patinet1 = Patient(**patient_info)

# Step3: pass the object/ model into function
insert_patient_data(patinet1)