import time
 
def timer(func):
  
  def wrapper():
    start=time.time()
    func()
    end=time.time()
    
    print("Time taken:",end-start)
  return wrapper

@timer
def greet():
  print("Hello bro")
  time.sleep(2)

greet()