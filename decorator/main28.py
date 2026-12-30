def first(func):
  def wrapper():
    print("First starts")
    func()
    print("first Ends")
  return wrapper

def second(func):
  def wrapper():
    print("Second starts")
    func()
    print("Second Ends")
  return wrapper

@first
@second
def greet():
  print("Hello World")
  
greet()