from collections.abc import Callable

def add(a:int,b:int)->int:
  return a+b

def execute(func:Callable[[int,int],int])->None:
  result=func(10,20)
  print(result)
  
execute(add)