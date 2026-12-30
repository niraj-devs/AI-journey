#deserialization(model_validate())

from pydantic import BaseModel, Field
class Student(BaseModel):
  name:str
  age:int

#dictionary format
data={
  "name":"Niraj",
  "age":22
}

student=Student.model_validate(data) #converts into object format
print(student)
print(type(student))