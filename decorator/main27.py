def my_decorator(func):
  def wrapper(*args,**kwargs):
    print("Before execution")
    func(*args,**kwargs)
    print("After Execution")
  return wrapper
@my_decorator
def greet(name):
  print("hello",name)
  
greet("Niraj")