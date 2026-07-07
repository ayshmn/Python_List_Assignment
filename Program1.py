# 1. Write a python program to sum all the items in a list.


# Using for loop
numbers = [10,20,30,40,50]
sum = 0
for num in numbers :
    sum = sum + num
print("sum of all numbers:",sum)


# Using while loop

numbers = [10,20,30,40,50]
sum = 0
i = 0
while i<len(numbers):
    sum = sum + numbers[i]
    i = i+1
    print("sum of all numbers:",sum)


# using normal method

numbers = [10,20,30,40,50]

total = sum(numbers)

print("sum of numbers:", total)


