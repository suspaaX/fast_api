

# def insert_patient(name:str,age:int):

#     print(name)
#     print(age) 

# insert_patient("shyma","65")
# facing same error def int str then we are insert sboth string function def is only for int str type not must be desired input


# def update_patient(name,age):
#     if type(name) == str and type(age)==int:
    
#         print(name,age) 
#     else:
#         raise ValueError("name should str and age should int only")

# update_patient("raju",90)




from pydantic import BaseModel
from typing import List,Dict


class Patient(BaseModel):
    name :str
    age:int
    weight:float
    married:bool
    allergies:List[str]
    contact:Dict[str]

def insert_patient_data(patient:Patient):

    print(patient.age)
    print(patient.name)
    print(patient.weight)
    print('inserted')

def update_patient_data(patient:Patient):

    print(patient.age)
    print(patient.name)
    print(patient.weight)
    print('updated')

patient_info = {'name':'rinku','age':'30','weight':45.5,}

pateint1 = Patient(**patient_info)

# insert_patient_data(pateint1)

update_patient_data(pateint1)



