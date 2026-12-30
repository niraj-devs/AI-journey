# default values using default_factory

from pydantic import BaseModel, Field
class Student(BaseModel):
  name:str
  subjects:list[str]=Field(default_factory=list)

s1=Student(name="Niraj")
s2=Student(name="Amit")

print(s1.name)
print(s1.subjects)
print(s2.name)
print(s2.subjects)