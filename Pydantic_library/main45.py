#serialization(model_dump_json())

from pydantic import BaseModel, Field
class Student(BaseModel):
  name:str
  age:int

student=Student(
  name="Niraj",
  age=22
)

data=student.model_dump_json() #converts into json
print(data)
print(type(data))