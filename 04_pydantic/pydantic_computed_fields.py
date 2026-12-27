"""
Implentation of computed fields, where weight and height is used to calculate bmi of the patient,
weight be in kg
height be in meter/ mtr
"""

from pydantic import BaseModel, computed_field

class Patient(BaseModel):
    name: str
    age: int
    weight: float # in kg
    height: float # in mtr

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/self.height**2,2)
        return bmi

def insert_patient_data(patient: Patient):
    print('weight', patient.weight)
    print('height', patient.height)
    print('bmi', patient.bmi) # function name should be exact
    print('!!!Patient Inserted Successfully!!!')

patient_info = {'name':'sama','age': '50', 'weight': 100, 'height': 1.70}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)