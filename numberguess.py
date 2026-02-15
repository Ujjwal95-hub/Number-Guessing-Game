import random

RandomNum = random.randint(1, 100)
number = -1
guesses = 0

while (number != RandomNum):

    number = int(input("Guess the number: "))
    if(number > RandomNum):
        print("Lower Number Please")
        guesses += 1

    elif (number < RandomNum):
        print("Higher Number Please")
        guesses += 1

print(f"You have guessed the number {number} correctly in {guesses} attempt!")
