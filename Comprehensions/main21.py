# numbers=[1,2,3,4,5,6]
# squares={n for n in numbers if n%2==0}
# print(squares)

numbers = [1, 2, 3, 4, 5, 6]

even = {"EVEN" if n % 2 == 0 else "ODD"  for n in numbers }

print(even)