from pydantic import BaseModel

class Address(BaseModel):
    
    city: str
    district: str
    country: str
    
class Patient(BaseModel):
    
    name: str
    age: int
    address: Address
    
address_info = {'city': 'Chandragiri', 'district': 'Kathmandu', 'country': 'Nepal'}
address1 = Address(**address_info)

patient_info = {'name':'sama','age':40, 'address': address1}
patient1 = Patient(**patient_info)

print()
print('Pateint information:',patient1)

print()

temp = patient1.model_dump() # converts pydantic model into dictionary
print('dictionary:',temp)
print(type(temp))

print()

temp1 = patient1.model_dump_json() # converts pydantic model into json
print('json:',temp1)
print(type(temp1))

print()