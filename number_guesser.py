import random as rn

print("Welcome to number guess game")

random_number = rn.randint(1, 100)
print(random_number)

num_of_guesses = 0
guesses_made = []

## HAD TO CHANGE FOR LOOP TO A WHILE LOOP AS FOR LOOP CAUSED NUM OF GUESSES TO BECOME IRRLEVENT
## AND MADE THE GAME ONLY GIVE 5 GUESSES
while num_of_guesses < 5:
    guess = int(input("\n Please enter your guess: "))
    print(guesses_made)

    ## MOVED THIS LINE TO BEFORE INCREMENT INCREASE IN NUM OF GUESSES
    ## SO A GUESS ISN'T TAKEN AWAY
    if guess in guesses_made:
        print("\n Guess has already been made, try again")
        continue ## CONTINUE STARTS LOOP AGAIN WITHOUT USING A GUESS

    num_of_guesses += 1

    if guess == random_number:
        print("\n Well done you got the number")
        break
    elif guess > 100 or guess < 1:
        print("\n Number has to be between 1 and 100")

    if guess > random_number:
        print("\n Too high")
        guesses_made.append(guess)
        if num_of_guesses == 5:
            print("Out of guesses")
    elif guess < random_number:
        print("\n Too low")
        guesses_made.append(guess)
        if num_of_guesses == 5:
            print("\n Out of guesses")