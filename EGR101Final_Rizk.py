import random

#Note:
#This is my last final, and I have nothing else to do so I stayed a little longer and made this game a little more fun.
#Hope you like indana jones as much as I do:)

def difficulty():
    print("\n""Indiana Jones: Chose the Challace""\n")
    diff = int(input("Prefered level of difficulty:" "\n" "1) Easy: 1-10" "\n" "2) Medium: 1-100" "\n" "3) Hard: 1-1000" "\n""Enter Number Here: "))
    return 10**diff

def random_number():
    return random.randrange(X)

def gameplay():
    print("\n""Hello Indy. Please, chose a challace. Your life depends on it.""\n")
    attempt = 0
    while True:
        attempt = attempt + 1
        guess = int(input("Try guessing a number corrisponding to a challace: "))
        if guess > X:
            print("You chose... poorly. Out of range.""\n")
            continue
        elif guess < 1:
            print("You chose... poorly. Out of range.""\n")
            continue
        elif guess > Y:
            print("You chose... poorly. Too large.""\n")
            continue
        elif guess < Y:
            print("You chose... poorly. Too small.""\n")
            continue
        elif guess == Y:
            print("You chose... wisely.""\n")
            print(f"it took you",attempt,"attempts. Play Again!")
            break
        else:
            print("You chose... Nothing?""\n")

X = difficulty()
Y = random_number()
gameplay()