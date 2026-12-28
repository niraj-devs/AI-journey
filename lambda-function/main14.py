numbers=[1,2,3,4,5,6]
is_even=lambda n:n%2==0

result=filter(is_even,numbers)
print(list(result))