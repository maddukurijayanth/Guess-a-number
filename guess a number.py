import random
print("guess a number in between range")

low = int(input("first: "))
high = int(input("last: "))

num = random.randint(low,high)
ch = 7
gu  = 0

while ch>=gu:
    gc += 1
    guess = int(input('Enter your guess: '))

    if guess == num:
        print(f'Correct! The number is {num}. You guessed it in {gc} attempts.')
        break

    elif gc >= ch and guess != num:
        print(f'Sorry! The number was {num}. Better luck next time.')

    elif guess > num:
        print('Too high! Try a lower number.')

    elif guess < num:
        print('Too low! Try a higher number.')


