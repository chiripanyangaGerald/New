import random


random_num = random.randint(1, 100)
count = 0


while True:
   
    guess = int(input("Guess a number between 1-100: "))
    count += 1
    

    if guess > random_num:
        print("Too high")
    elif guess < random_num:
        print("Too low")
    else:
        print(f"Found! You took {count} attempts")
        break