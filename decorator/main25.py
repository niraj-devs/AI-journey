def greet():
  print("hey yami!")
  
def execute(function):
  print("started execution")
  function()
  print("completed execution")
  
execute(greet)