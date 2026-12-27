"""
Implementation of single field validation using field validator,
checks email domain to be college.edu.np
transforms name into capital
checks age is between 0 and 100
"""

from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Dict

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    # custom data validation using field validator
    @field_validator('email')
    @classmethod
    def email_validation(cls, value):
        valid_email_domain = ['college.edu.np']
        domain_name = value.split('@')[-1]
        
        if domain_name not in valid_email_domain:
            raise ValueError('Invalid email domain')
        
        return value
    
    # transformation using field validator
    @field_validator('name')
    @classmethod
    def transform_upper(cls,value):
        return value.upper()
    
    # implement mode parameter and its use case in field validator, pass value before or after type coersion
    @field_validator('age', mode='after') # after = value received after type coersion, default = after
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')
            
def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'sama', 'email':'xyz@college.edu.np', 'age': '50', 'weight': 00, 'married': True, 'allergies': ['cold', 'dust'], 'contact_details':{'phone':'9700000000'}}

patient1 = Patient(**patient_info) # both validation and type coercion takes place in this step

update_patient_data(patient1)