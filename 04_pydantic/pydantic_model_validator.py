"""
Implementation of model validation to validate multiple field
validate the emergency contact for patient with age 'ge' to 60
"""

from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @model_validator(mode='after')
    @classmethod
    def validate_emergency_contact(cls, model):
        if model.age >= 60 and not ('emergency_contact' in model.contact_details or 'emergency' in model.contact_details):
            raise ValueError(f'Please add emergency_contact in the contact details: {model.contact_details}')
        else:
            return model

def insert_patient_data(patient: Patient):
    print('!!!Patient Inserted Successfully!!!')

patient_info = {'name':'sama', 'email':'xyz@gmail.com', 'age': '70', 'weight': 00, 
                'married': True, 'allergies': ['cold', 'dust'], 
                'contact_details':{'phone':'9700000000', 'emergency': '97000000'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)