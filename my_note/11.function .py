#function
# def my_function():
#     print("my name is ")
#     print("Talha")
# my_function()
#-----------------------------------------

#parameter and argument
# def my_name(fname):
#     print(fname + "Aksoy")
# my_name("Talha")

#-----------------------------------------

#dipnot
# def my_fullname(first_name,lastname):
#     print(first_name + lastname)
# my_fullname("Hasan Talha" , "Aksoy")

#-----------------------------------------

#dinamic parameter and 2 parameter 
# def my_name(*args):
#     print("My surname name is "+ args[2])
# my_name("Hasan","Talha","Aksoy")

#-----------------------------------------

#An indefinite number of arguments
# def my_name(**kwargs):
#     print("My name is: " + kwargs["Name"])
# my_name(Name="Hasan Talha",surname="Aksoy")

#-----------------------------------------

#default argument of function
# def my_country(country="Turkiye"):
#     print("My countrys is:" + country)
# my_country()
# my_country("indian")
# my_country("norwey")

#-----------------------------------------

#type of argument
# def my_fruit_Function(food):
#     for i in food:
#         print(i)

# Fruits=["Aple","Banana","kiwi","Fig"]
# my_fruit_Function(Fruits)

#-----------------------------------------

#return key
# def my_function(x):
#     return x*7
# result= my_function(3)
# print(result)
# print(my_function(5))
# print(my_function(7))

#-----------------------------------------

#why we are use return key every single function
# def my_sum(x,y):
#     result= x + y
#     return result #print(result) -> It only prints to the screen. 
# result=my_sum(3,4)
# print(result)

# new_result= my_sum(result,12)*2
# print(new_result)

#-----------------------------------------

#nested function return
# def my_sum(x,y):
#     result= x + y
#     return result
# print(my_sum(my_sum(3,4),12))

#-----------------------------------------

#pass key

# def free_function():
#     pass # same -> ... 
#-----------------------------------------

# * and /  * after -> x=y     / before -> x,y
# def my_funtion(x,y,/,*,a,b):
#     print(x+y+a+b)
# my_funtion(2,3,a=3,b=6)

#-----------------------------------------

#function with for loop
# def say_Hello():
#     return "Hello Python"

# for i in range(7):
#     print(f"{i+1}.{say_Hello()}")

#-----------------------------------------

#more than one return 
# def my_control(x):
#     if(x>0):
#         return "positive"
#     elif(x<0):
#         return "negative"
#     else:
#         return "zero"
    
# print(my_control(6))
# print(my_control(-1))
# print(my_control(0))

#-----------------------------------------

#use 2 nested function 
# def square(number):
#     return number**2

# def square_sum(x,y):
#     sum_result= x + y
#     return square(sum_result)

# result=square_sum(3,4)
# print(result)

#-----------------------------------------

#nested function
# def outher_function(name):
#     def greeting():
#         return f"Hello! ,{name}"
#     return greeting()

# print(outher_function("Talha"))

#-----------------------------------------

#more than one return 
# def sum(x,y):
#     return x + y

# def multiply(x,y):
#     return x * y

# def calculation(x,y):
#     sum_result= sum(x,y)
#     multiply_result= multiply(x,y)
#     return sum_result,multiply_result

# result = calculation(3,4)
# print(result)

#-----------------------------------------

#local scope and global scope
# number = 12 #global
# def my_function():
#     global number 
#     number =21
#     print(f"my value is : {number}") 
# my_function()
# print(number)

#-----------------------------------------

#recursion function
#factiorial
# def fac(n):
#     if (n==0 or n == 1):
#         result=1
#     else:
#         result = n* fac(n-1)
#         print(result)
#     return result
# fac(5)

#fibonacci
# def fib(n):
#     if(n<=0):
#         return 0
#     elif(n==1):
#         return 1
#     else:
#         return fib(n-1) + fib(n-2) # 0 1 1 2 3 5 8 

# for item in range(7):
#     print(fib(item),end=" ")

#summary n to 6 
# def summary(n):
#     if(n>0):
#         result=n+ summary(n-1) # 6 + sum5 , 5 + sum4 , 4 + sum3 , 3 + sum2 , 2 + sum1 , 1 + sum0
#         print(result)
#     else:
#         result = 0
#     return result 
# print(summary(6))




