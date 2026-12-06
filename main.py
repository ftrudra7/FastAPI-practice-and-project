from fastapi import FastAPI
import json

app = FastAPI()     #we created an object for our fast api

@app.get('/')       #Creating a decorator
                    #Endpoint -> The URL path where the message below should be displayed
                    
def greet():        # created a function
    return{"Hello, I am Doom!"}


@app.get('/hello')
def hello():
    return {"This is our hello page"}

""" 
Loading JSON via helper function
"""

def get_data():                 #Helper function
    with open("students.json", "r") as file:    #Helper function
        return json.load(file)         #Helper function
    
@app.get('/students')
def student():
    return get_data()