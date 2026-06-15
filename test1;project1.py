secret = 34
print("You have 5 lives remaining")
life = 5
guess = int(input("Please enter your guess: "))
while guess != secret:
    print("That was not the number but:")
    if (guess - secret) < 10 and (guess - secret) > -10:
        print("You are hot🔥")
    elif (guess - secret) < 20 and (guess - secret) > -10:
        print("You are warm")
    elif (guess - secret) < 30 and (guess - secret) > -10:
        print("You are cold")
    else:
        print("You are freezing")
    life = life - 1
    print("You have ", life, " lives remaining")
    guess = int(input("Please enter your guess: "))
    if life == 0:
        print("No more lives left")
        break
else:
    print("YOU GOT IT")
