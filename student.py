from pydantic import BaseModel

class Student(BaseModel):
    name: str
    college: str
    department: str

s1 = Student(name="Byomkesh Bakshi", college="Presidency College", department="CSE", age=33)

print(s1)