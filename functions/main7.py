def students(**kwargs):
  for key, value in kwargs.items():
    print(key,":",value)
    
students(name="Rahul",age=21,course="Java")