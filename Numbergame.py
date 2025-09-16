import random
auto = random.randint(1,100)
for i in range (7):
    user = int(input("Guess the number"))
    if (user<auto):
        print("Guess is too low. Attempt left = ",6-i)
        continue
    elif(user>auto):
        print("Guess is too high. Attempt left = ",6-i)
        continue
    else:
        print("Congratulations! YOu guessed the write number")
        break
print("Out of attempts, the correct number was ",auto)