#deserialization(model_validate_json())

from pydantic import BaseModel, Field
class Student(BaseModel):
  name:str
  age:int

#dictionary format
json_data='{"name":"Niraj", "age":22}'

student=Student.model_validate_json(json_data) #converts into object format
print(student)
print(type(student))