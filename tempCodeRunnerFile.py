import joblib
import pandas as pd
from fastapi import FastAPI


model = joblib.load('Mental_Health_Model.pkl')

app = FastAPI()


@app.get('/')
def greet():
    return {'Welcome to Sheryians AI School Guys'}