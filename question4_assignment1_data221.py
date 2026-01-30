from random import random   #import random module

values = [random() for i in range(20)]   #Generates a random list using random() function
values.sort()     #Sorts the list
x = random()
print(f"Sorted list: {values}")
print(f"The value of x: {x}")

#Finding the first matching index
for i in values:
    if x <= i:
        print(f"The first matching index greater than or equal to x({x}): {i}")
        break