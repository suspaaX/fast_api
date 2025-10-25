# uvicorn main:app --reload  run your api in browser


from fastapi import FastAPI
import json

app = FastAPI()


def load_data():

    with open ("patients.json","r") as f:
        data = json.load(f)

    return data

# print(load_data())


@app.get("/")
def hello():
    return {"message":"PATIENCE MANGEMENT SYSTEM API"}

@app.get("/about")
def about():
    return {"message":"a fully functional api to manage your patient record."}


@app.get("/view")
def view():
    data =  load_data()
    return data

# print(load_data())
# print(view())


@app.get("/patient/{patient_id}")
def view_patient(patient_id: str):
    #load all data
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    return{"data not found"}
