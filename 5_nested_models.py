from pydantic import BaseModel

class Address(BaseModel):

    city:str
    state:str
    pincode:str


class Patient(BaseModel):

    name :str
    age:int
    gender:str
    address:Address # str 'h-22/314,railway colony ,city - fatuha state -bihar pin -803201'


address_dict = {'city':'fatuha','state':'bihar','pin':'9803201'}

address1 = Address(**address_dict)

patient_dict = {'name':'abhi','age':35,'gender':'male','address':address1}

patient1 = Patient(**patient_dict)

print(patient1)





