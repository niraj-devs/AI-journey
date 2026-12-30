#default values

from pydantic import BaseModel,Field
class Stduent(BaseModel):
  name:str=Field(min_length=3)
  age:int=Field(le=30,ge=18,default=18)
student=Stduent(name="Niraj")
print(student.name)
print(student.age)