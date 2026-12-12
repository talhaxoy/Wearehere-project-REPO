input_number=int(input("Enter a number: "))
isPrime=True
if (input_number < 0):
    print("Please enter a positive number.")
elif (input_number == 0 or input_number == 1):
    print(f"{input_number} is not a prime number.")
else:
    for i in range(2,int(input_number**0.5)+1):
        if (input_number % i == 0):
            isPrime=False
            break
if (isPrime):
    print(f"{input_number} is a prime number.")
else:
    print(f"{input_number} is not a prime number.")