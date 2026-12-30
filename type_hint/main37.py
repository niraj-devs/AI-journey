# class Student:
#   def __init__(self,name,age):
#     self.name=name
#     self.age=age
# student=Student("Rahul",20)
# print(student.name)
# print(student.age)

from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int


student = Student(name="Rahul", age=22)

print(student.name)
print(student.age)