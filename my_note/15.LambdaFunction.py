#lambda
sum = lambda x : x+10
print(sum(9))

multiply = lambda x,y,z : x + y + z 
print(multiply(1,2,3))

get_square = lambda x:x**2
print(get_square(2))

#-------------------------------------

#lambda with condiciton
check_sign = lambda x: "positive" if x > 0 else "Negative"
print(check_sign(2))
print(check_sign(-2))

#--------------------------------------

#map() fonksiyonu
def multiply(x):
    return x*2
numbers = [23,21,19,17]
result = map(multiply,numbers)
print(list(result))

#--------------------------------------

#map() function with lambda 
numbers = [23,21,19,17]
result = map(lambda x: x*2,numbers)
print(list(result))

#--------------------------------------

#2 list with map and lambda
numbers = [23,21,19,17]
number1= [10,20,30]
result= map(lambda x,y : x + y,numbers,number1)
print(list(result))

#--------------------------------------

#map with conditions 
number1= [10,20,30,21]
result = map(lambda x: "even" if (x%2 == 0 ) else "odd",number1)
print(list(result))

#--------------------------------------

#filter function
number1= [10,20,30]
fruits  = ["pineapple","fig","cherry"]
result = filter(lambda x : len(x) >=5 , fruits)
print(list(result))

#--------------------------------------

#sorted function
sort_number = [1,45,6,7,8,-2,-84]
result = sorted(sort_number,key= lambda x : abs(x),reverse=False)
print(list(result))

#--------------------------------------
def my_function(n):
    return lambda x:x*n

result = my_function(4)
resul2 = my_function(7)
print(result(15))
print(result(10))

#--------------------------------------
from functools import reduce
#reduce function 
number1= [10,20,30]
result = reduce(lambda x , y: x + y,number1)
print(result)
