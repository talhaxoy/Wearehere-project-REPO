import random
RandomNumber = random.randint(1, 10)
attempts=5
score=100
print("Welcome to the Random Number Guessing Game!")
print("You have 5 attempts to guess the number between 1 and 10.")
print("Your score will decrease by 20 points for each incorrect guess.")
print(f"Your score is: {score}")
while attempts > 0:
    guess = int(input("Guess a number between 1 and 10: "))
    if (guess <1 or guess >10):
        print("Invalid input! Please enter a number between 1 and 10.") 
        continue
    attempts -= 1
    if guess == RandomNumber:
        print("Congratulations! You guessed the number.")
        print(f"Your score is: {score}")
        break
    elif guess < RandomNumber:
        print("Too low! Try again.")
    else: 
        print("Too high! Try again.")
    attempts-=1
    score-=20

    if (attempts > 0):
        print(f"You have {attempts} attempts left.")
    else:
        print("Sorry, you've run out of attempts. The number was:", RandomNumber)
        print(f"Your score is: {score}")