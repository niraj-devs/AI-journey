# numbers=[1,2,3,4,5]
# squares={}
# for n in numbers:
#   squares[n]=n*n
  
# print(squares)

#new_dict = {key: value for item in iterable}
#dict comprehension
numbers = [1, 2, 3, 4, 5]

squares = {n: n * n for n in numbers}

print(squares)
