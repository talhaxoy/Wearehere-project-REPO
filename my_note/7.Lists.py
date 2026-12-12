List=["watermelon","apple","banana","cherry","grapes","kiwi","mango","orange","papaya","pear"]
myList=(("watermelon","apple","banana","cherry","grapes","kiwi","mango","orange","papaya","pear"))
print(List)
print(type(List))
print(List[1])

print(len(List))
print(type(myList))
print(myList)
#list siralidir - degistirilebilir - indexlenebilir - yinelenebilir - karisik veri tipidir

fruits=["apple", "banana", "cherry","apple"]
fruit=list(dict.fromkeys(fruits)) #removes duplicates from the list
print(fruit)

#list methods
fruits=["apple", "banana", "cherry"] + ["orange", "kiwi", "mango"] #concatenation of lists
print(fruits)

fruits=["apple", "banana", "cherry"]
fruit2=["orange", "kiwi", "mango"]
newlist=fruits+fruit2
print(newlist)

fruits=["apple", "banana", "cherry"]
newlist=fruits+ ["orange", "kiwi", "mango"]
print(newlist)

#append() method adds an item to the end of the list
cars=["Ford", "BMW", "Volvo"]
cars.append("Honda")
print(len(cars))
print(cars[3])


#insert() method adds an item at the specified index
cars=["Ford", "BMW", "Volvo"]
cars.insert(1, "Honda")
print(len(cars))
print(cars)

#extend() method adds the elements of a list (or any iterable), to the end of the current list
lemons=["lemon", "lime", "orange"]
fruits=["apple", "banana", "cherry"]
fruits.extend(lemons)
print(fruits) # we can also extend with a tuple, set, dictionary, string, etc. but it will add the elements of the iterable to the list, not the iterable itself.

#copy() method returns a copy of the list
fruits=["apple", "banana", "cherry"]
newFruits=fruits.copy()
newFruits.append("orange")
print(newFruits)

#slice method returns a part of the list
fruits=["apple", "banana", "cherry", "orange", "kiwi", "mango"]
newFruits=fruits[:] #returns a copy of the list
newFruits.append("strawberry")
print(newFruits)
print(len(newFruits))

#copy library 
import copy 
list1=[[1,2],[3,4]]
newlist=copy.deepcopy(list1)
newlist[0][0]=10
newlist[0][1]=20
newlist[1][1]=30
print(newlist)
print(len(newlist))

#pop
fruit=["apple","banana","strawberry"]
newDeleteItem= fruit.pop()
print(fruit)
print(newDeleteItem)

#delete
#del fruit
#print(fruit)

#clear
# fruit.clear()
# print(fruit)

#index
result=fruit.index("apple")
print(result)

#count
result2=fruit.count("apple")
print(result2)

#sort
numbers=[19,34,5546,76,8,778,98,789]
fruit.sort(key=str.lower)
print(fruit)
numbers.sort()
print(numbers)

#reverse sort
fruit.sort(reverse=True)
print(fruit)
numbers.sort(reverse=True)
print(numbers)

fruit.reverse()
print(fruit)