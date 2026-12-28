def add(*args):
  total=0
  
  for num in args:
    total=total+num
    
  return total

print(add(10,20))
print(add(10,20,30,40))
print(add(1,2,3,4,5,6,7,8,9,10))