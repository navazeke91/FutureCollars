number = random.randint(1, 10)
guess = int(input("Guess a number between 1 and 10: "))
while guess != number:
    guess =int(input("Wrong! try again: "))
print("Congratulations, you guessed the number!", number)