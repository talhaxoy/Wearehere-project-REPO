#break 
i=0 # i= increment  d= deacrement
while (i<7):
    print(i)
    if(i==5):
        break #break stops the loop when the condition is met
    i+=1
print("\nwhile loop is done")

#continue
while(i<=7):
    i+=1
    if(i==4):
        continue #continue skips the current iteration and moves to the next one
    print(i)
print("\nwhile loop is done")

#else
while(i<=7):
    print(i)
    i+=1
else:   print("while loop is failed") #else block is executed when the loop condition is false
print("\nwhile loop is done")

#while loop with list
fruits=["apple","banana","cherry"]
while (i<=len(fruits)):
    print(fruits[i])
    i+=1

i=0
#example of while loop with list
my_Numbers=[]
while(i<7):
    input_number=int(input("enter a number:"))
    my_Numbers.append(input_number)
    i+=1
my_Numbers.sort() #sorts the list in ascending order
print(my_Numbers)

x=0
while(x<7):
    print(my_Numbers[x])
    x+=1

#example of while loop with % operator
start_number=int(input("enter a starting number:"))
end_number=int(input("enter an ending number:"))
while(start_number<=end_number):
    if(start_number%2==0):
        print(f"{start_number} is even number")
    else:
        print(f"{start_number} is odd number")
    start_number+=1

#example of while loop with break and continue
while(True):
    name=input("enter your name:")
    if(name==" "):
        print("name cannot be empty")
        continue
    else:
        break   
print(f"welcome {name}")

#factorial of a number using while loop
number=int(input("enter a number:"))
factorial=1
i=1
while(i<=number):
    factorial=factorial*i
    i+=1
print(f"factorial of {number} is {factorial}")