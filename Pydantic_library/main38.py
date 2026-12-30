#use of pydantic model

from pydantic import BaseModel
class Student(BaseModel):
  name:str
  age:int
student=Student(name="Rahul",age="22")
print(student.name)
print(student.age)