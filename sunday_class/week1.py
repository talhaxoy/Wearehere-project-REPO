# / bolme 
# // tam bolme 
# a+=1
# ---------------------------------------------------
    # example 1:
# apple=3
# banana=5
# if(apple>banana):
#     print("apple is more expensive than banana")
# else:
#     print("banana is more expensive than apple")

# ---------------------------------------------------

    #exapmle 1 other way 
# apple = int(input("enter price of the apple :"))
# banana =int(input("enter price of the banana:"))

# if(apple>banana):
#     print("apple is more expensive than banana")
# else:
#     print("banana is more expensive than apple")

#----------------------------------------------------

    #example2
# number = int(input("enter your number:"))
# if (number > 0):
#     print("your number is positive.")
# elif(number == 0):
#     print("your number is neither positive nor negative.")
# else:
#     print("your number is negative.")

#------------------------------------------------------

    #example 3
# word=input("enter your word:") #hello
# i=0
# while(i<(len(word))):
#     print(word[i])
#     i+=1
#------------------------------------------------------

# word=input("enter your word:") #hello
# for i in word:
#     print(i)

#------------------------------------------------------
    #example 4
# for i in range(100):
#     if(i%4==0 and i%3==0):
#         print(i)

#------------------------------------------------------ 
#     #example 5
# constant_number=7
# while(True):
#     guess_number=int(input("enter number between 0-10: "))
#     if(guess_number == constant_number):
#         print("done!!")
#         break
#     else:
#         print("pls try again!!")
    
#---------------------------------------------------------
    #example 6
# constant_number = 7
# count=0

# while True:
#     guess_number=int(input("enter number between 0-10:"))
#     count+=1
#     if(guess_number==constant_number):
#         print("Done!")
#         break
#     else:
#         print("try again")   
# print(f"you found in your {count}. try")

#---------------------------------------------------------
    #example 8 
# students=["Ali","Ayse","Mehmet"]
# ages=[14,15,16]

# for i  in range(len(students)):
#     print(f"{students[i]} is {ages[i]} years old")

#---------------------------------------------------------
    #example 8 other way 
# i=0
# students=["Ali","Ayse","Mehmet"]
# ages=[14,15,16]

# while(i<len(students)):
#     print(f"{students[i]} is {ages[i]} years old")
#     i+=1

# ---------------------------------------------------
#     #example 9
# square=[]
# for i in range(20):
#     if(i%2 == 0):
#         i**=2
#         square.append(i)
        
# print(square)

# ---------------------------------------------------   
    #example 10
# names=["Ali","Ayse","Mehmet","Fatma","Fatma"]
# print(type(names))
# new_name_list=set(names)
# print(new_name_list)
# print(type(new_name_list))

# ---------------------------------------------------
    #example 11
# sentence=input("enter your sentence:")
# word_long=sentence.strip()
# print(f"you have {len(word_long)} charachter in your sentence")

# word_count=sentence.split()
# print(word_count)
# print(f"your have {len(word_count)} words in your sentence")

# unique_words=list(set(word_count))
# print(unique_words)
# print(type(unique_words))

# unique_words.sort()
# print(unique_words)
# print(f"your longest word is :{unique_words[-1]}")

# longest_word=""
# for longest in unique_words:
#     if(len(longest)> len(longest_word)):
#         longest_word=longest
# print(f"your longest word is {longest_word}")

# ---------------------------------------------------
    #example 12 
# empty_dict={
#     "names":[],
#     "ages":[]
# }

# for i in range(2):
#     name=input("enter student name")
#     empty_dict["names"].append(name)
    
#     age=input("enter student age:")
#     empty_dict["ages"].append(age)
    
# print(empty_dict)
    

