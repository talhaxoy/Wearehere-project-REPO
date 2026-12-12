#if elif else statements
username="Nalan"
pasword="1234"
if input("enter your username:") == username:
    if input ("enter your password:") == pasword:
        print("welcome to my world!")
    elif input("enter your password:") != pasword:
        print("wrong password!")
    elif input("enter your username:") != username:
        print("wrong username!")
    else:
        print("wrong username and password!")

