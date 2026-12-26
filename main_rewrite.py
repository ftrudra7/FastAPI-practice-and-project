from fastapi import FastAPI, HTTPException, Path, Query

from pydantic import BaseModel, field_validator, computed_field, Field, EmailStr
import json

app = FastAPI() #object

@app.get("/") #decorator

def greet():
    return {"Hello, boss!"}

@app.get("/hello")
def hello():
    return {"This is hello page"}