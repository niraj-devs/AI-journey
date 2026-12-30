#optional+required fields

from pydantic import BaseModel
class Student(BaseModel):
  name:str  #required field
  age:int|None=None  #optional field
student=Student(name="Niraj")
print(student.name)
print(student.age)