"""
Impelmented nested model, where Address pydantic model is nested in Patient pydantic model
"""

from pydantic import BaseModel

class Address(BaseModel):
    
    city: str
    district: str
    country: str
    
class Patient(BaseModel):
    
    name: str
    age: int
    address: Address # nesting, pass Address pydantic model 
    
# pydantic object for Address pydantic model
address_info = {'city': 'Chandragiri', 'district': 'Kathmandu', 'country': 'Nepal'}
address1 = Address(**address_info)

# pydantic object for Patient pydantic model
patient_info = {'name':'sama','age':40, 'address': address1}
patient1 = Patient(**patient_info)

print(patient1)