#FastAPI is a framework for building APIS
from fastapi import FastAPI

app= FastAPI()
@app.get("/") #listens for get requests at /
def root():
    return{"Message": "Hello world"}