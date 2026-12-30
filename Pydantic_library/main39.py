#required field

from pydantic import BaseModel
class Student(BaseModel):
  name:str #required field
  age:int #required field
student=Student(name="Niraj",age=22)
print(student.name)
print(student.age)