#Nested models

from pydantic import BaseModel

class Address(BaseModel):
  city:str
  state:str
  pincode:int
  
class Stduent(BaseModel):
  name:str
  age:int
  address:Address #it means address field must contain data that follows the Address Model
  
student=Stduent(
  name="Niraj",\
  age=22,
  address={
    "city":"Chittoor",
    "state":"AP",
    "pincode":517501
  }
)
print(student)
print(student.address.city)
  