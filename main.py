from fastapi import FastAPI, HTTPException, Path
import json

app = FastAPI()  # we created an object for our fast api


@app.get("/")  # Creating a decorator
# Endpoint -> The URL path where the message below should be displayed


def greet():  # created a function
    return {"Hello, I am Doom!"}


@app.get("/hello")
def hello():
    return {"This is our hello page"}


""" 
Loading JSON via helper function
"""


def get_data():  # Helper function
    with open("students.json", "r") as file:  # Helper function
        return json.load(file)  # Helper function


@app.get("/stud")
def student():
    return get_data()


""" 
Demonstrating Path Parameters
"""


@app.get("/students/{student_id}")
def get_id(
    student_id: str = Path(
        ...,  # Customized path parameters
        description="The Id of the student",  # Customized path parameters
        example=["S001"],  # Customized path parameters
    )
):
    data = get_data()

    if student_id not in data:
        raise HTTPException(
            status_code=404, detail=f" Student with id '{student_id}' not found"
        )
    return data[student_id]


"""
http://127.0.0.1:8000/filter?course=Python

? -> after this our query is present
course=Python -> this is key-value pair
"""


@app.get("/filter")
def filter_student(course: str):
    data = get_data()

    # if course not in data:
    #     return data

    filtered = {}
    for student_id, info in data.items():
        if info["course"] == course:
            filtered[student_id] = info

    return filtered
