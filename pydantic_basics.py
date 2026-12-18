""" 
PYDANTIC FUNDAMENTALS
"""

""" 
Step-1 - The problem
A normal dictionary accepts ANYTHING, nobody checks that data
"""
bad_students = {
    "name":"",
    "age" :"Twenty",
    "marks" :150,
    "email" : "not-an-email"
}
print(bad_students)

    
    

""" 
Step-2 - BASEMODEL + TYPE HINTS
we describe a student once, 
python checks every student against it
"""
from pydantic import BaseModel, Field, EmailStr, field_validator, computed_field

# class SimpleStudent(BaseModel):
#     name : str
#     age : int
#     marks : int
    
# s = SimpleStudent(name="Arav Sharma", age=21, marks=80)
# print(s.name, s.age, s.marks)



""" 
Step-3 - FIELD() RULES
gt = greater than               lt = less than
ge = greater or equal           le = less or equal 
"""

# class RuleStudent(BaseModel):
#     name    : str = Field(..., min_length=2, max_length=50)
#     age     : int = Field(..., gt=0, lt=100)
#     marks   : int = Field(..., gt=0, le=100)
#     course  : str = "Python"
#     phone   : str | None = None
    
    
    
""" 
STEP-4 - EMAILSTR : checks whether the text really looks like an email
"""

# class EmailStudent(BaseModel):
#     name : str
#     email : EmailStr
    
# s = EmailStudent(name="Kabir Singh", email="kabirsingh@gmail.com")
# print(s.name)
# print(s.email)



""" 
Step-5 - FINAL STUDENT MODEL

@field_validator - our own custom rule,
@computed_field - a value pydantic calculates for us,
.model_dump() - 
"""

class Student(BaseModel):
    id      : str = Field(..., examples=["S001"])
    name    : str = Field(..., min_length=2, max_length=50)
    age     : int = Field(..., gt=0, le=100)
    course  : str = Field(..., max_length=50)
    marks   : int = Field(..., ge=0, le=100)
    email   : EmailStr
    
    #custom rule: name must contain only letters and spaces
    @field_validator("name")
    @classmethod
    def check_name(cls, value):#value = "name"
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain only letters and spaces")
        
        return value.title()
    
    #computed field
    @computed_field
    @property
    def grade(self) -> str:
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        else: 
            return "F"
    
s = Student(id="S001",
            name="aarav sharma",
            age=21,
            course = "Python",
            marks=88,
            email="aarav@gmail.com")
print(s.id)
print(s.name)
print(s.age)
print(s.course)
print(s.marks)
print(s.email)


"""Step-6"""
# .model_dump() - coverts a pydantic model into a standard python dictionary

data = s.model_dump()
print(data)
print(type(data))

""" 
Step-7 - CHECK OUR REAL DATA (students.json)
Every student in our file will go through the student model
"""

import json
with open("students.json", "r") as file:
    raw = json.load(file)
    
for student_id, info in raw.items():
    s = Student(id = student_id, **info) # **info- unpack the dictionary # key = value
    print(s.id, s.name, s.grade)
    
    info = {
    "name": "Aarav Sharma",
    "age": 20,
    "email": "aarav.sharma@example.com",
    "course": "Python",
    "marks": 92
  }
    s = Student(id = student_id,name="Aarav Sharma", age=20, email="aarav.sharma@example.com", course="Python", marks=92) 