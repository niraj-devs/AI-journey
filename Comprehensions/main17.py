# numbers=[1,2,3,4,5]
# even=[]
# for n in numbers:
#   if n%2==0:
#     even.append(n)

# print(even)will become 
#result = ["Even" if n % 2 == 0 else "Odd" for n in numbers]

numbers=[1,2,3,4,5]
even=[n for n in numbers if n%2==0]
print(even)