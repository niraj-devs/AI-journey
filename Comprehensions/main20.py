# numbers=[1,2,3,4,5]
# squares=set()
# for n in numbers:
#   squares.add(n*n)
# print(squares)

#set comprehesion
numbers=[1,2,3,4,5]
squares={n*n  for n in numbers}
print(squares)