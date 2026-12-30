#serialization(model_dump())

from pydantic import BaseModel, Field
class Student(BaseModel):
  name:str
  age:int

student=Student(
  name="Niraj",
  age=22
)

data=student.model_dump() #converts into dictionary 
print(data)
print(type(data))
