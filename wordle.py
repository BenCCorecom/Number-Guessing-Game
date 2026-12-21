import random as rn 

with open("words.txt", "r") as file:
    words = [word.strip().lower() for word in file]

## TAKES A RANDOM 5 LETTER WORD FROM WORDS FILE AND STORES IT AS WORDLE
wordle = rn.choice(words)

## SPLITS THE LETTERS IN THE WORLD UP INTO A LIST
wordlist = list(wordle)

print(wordlist)

print(wordle)

## HAD TO GET COLOUR DATA FROM CHATGPT CAUSE I COULDN'T FIND IT :(
green = "\033[92m"
yellow = "\033[93m"
grey = "\033[90m"
reset = "\033[0m"

num_of_guesses = 0

while num_of_guesses < 6:

    guess = input("Please choose your 5 letter word: ").lower()
    guesslist = list(guess)

    num_of_guesses += 1

    for i in range(5):
        if num_of_guesses < 7:
            if guesslist == wordlist:
                print("WORD CORRECT!!!")
                num_of_guesses = 7
            elif guesslist[i] == wordlist[i]:
                print(green + guesslist[i] + reset, " ")
            elif guesslist[i] in wordlist:
                print(yellow + guesslist[i] + reset, " ")
            else:
                print(grey + guesslist[i] + reset, " ")
        