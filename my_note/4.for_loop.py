fruits=["apple", "banana", "cherry"]
i=0
for items in fruits:
    print(items)
    i+=1
    print(f"{i}: {items}", end=" ") #end=" " prints in the same line

#list tuple dictionary and list = iterable is, iteration is the process of going through each item in an iterable one by one.

#range use with for loop
for items in range(0,10,2): #range(start, stop, step)
    print(items)
    if(items==6):
        break #breaks the loop when the condition is met
else:
    print("Loop is completed") 


#odd and even numbers with range in for loop
numbers = input("Enter a number: ")
for numbers in range(int(numbers)):
    if numbers % 2 == 0: # numbers %2 == 1 means odd numbers, numbers %2 == 0 means even numbers
        continue #skips the rest of the code in the loop for even numbers
    print(numbers) 
else:
    print("Loop is completed") 

for x in range(10):
    if (x== 5):
        pass #pass is a null statement, it is used as a placeholder for future code
             # ... is also a placeholder for future code 
    else:
        print(x)
else:
    print("Loop is completed")


def MyEmptyFunction():
    ...

list=[
    [18,20],
    [19,20],
    [20,20]
]

for items1, items2 in list:
    print(f"{items1}, {items2}")


for index,items in enumerate(fruits): #enumerate() adds a counter to an iterable and returns it in a form of enumerate object
    print(f"{index}: {items}")

names=["Talha", "Ali", "Ahmed"] 
ages=[24, 25, 26]

for name, age in zip(names, ages): #zip() takes iterables (can be zero or more), aggregates them in a tuple, and returns it.
    print(f"{name}: {age}")