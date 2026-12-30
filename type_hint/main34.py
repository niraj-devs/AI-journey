# from typing import Optional
# def get_student_age(age:Optional[int])->None:
#   if age is None:
#     print("Age not found")
#   else:
#     print("Age",age)

# get_student_age(22)
# get_student_age(None)


def get_student_age(age:int|None)->None:
  if age is None:
    print("Age not found")
  else:
    print("Age",age)

get_student_age(22)
get_student_age(None)