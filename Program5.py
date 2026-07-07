# 5. Write a python program to difference between two lists.

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

difference = list(set(list1) - set(list2))

print(difference)