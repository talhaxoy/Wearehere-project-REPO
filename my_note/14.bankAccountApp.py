def create_account(owner_name):
    return {"owner": owner_name,"Balance":0}

def deposit(account,amount):
    account["Balance"]+= amount
    print(f"{amount} basariyla yatirildi! Guncel bakiyeniz: {account["Balance"]}`dir.")

def withdraw(account, amount):
    if account["Balance"] >= amount:
        account["Balance"] -= amount
        print(f"Para basariyla cekildi! Guncel bakiyeniz {account["Balance"]}`dir.")
    else:
        print("Yetersiz hesap bakiyesi!")

def display(account):
    print(f"Guncel bakiyeniz {account["Balance"]}`dir.")


print("welcome our Bank Account APP")
owner = input("enter your name:")
account =create_account(owner)
while(True):
    print("1- Para yatir")
    print("2- Para cek")
    print("3- Para Bakiye Goruntule")
    print("4- Uygulamadan Cik!")
    choice=int(input("Seciminizi giriniz:(1-4)"))
    if choice == 1:
        amount = int(input("Lutfen yatirilacak miktari giriniz: "))
        deposit(account,amount)
    elif choice == 2:
        amount =int(input("Lutfen cekmek istediginiz miktari giriniz:"))
        withdraw(account,amount)
    elif choice == 3:
        display(account)
    elif choice == 4:
        print("Uygulamamizi tercih ettiginiz icin tesekkur ederiz :) ")
        break
    else:
        print("Lutfen gecerli bir numara giriniz!")