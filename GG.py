#imports random
import random

#allows user to choose difficulty by inputting a number
print("1. Easy (1–10)")
print("2. Medium (1–50)")
print("3. Hard (1–100)")

#creates a loop so if a choice is invalid it'll start over
while True:
    #tries an input
    try:
        choice = input("Select 1, 2, or 3: ")

        if choice == "1":
            max_num = 10
            break
        elif choice == "2":
            max_num = 50
            break
        elif choice == "3":
            max_num = 100
            break
        else:
            print("Invalid choice, enter a number 1-3.")
    #if choice is not a number makes them rechoose
    except ValueError:
        print("please enter a number 1-3")
    
#sets a variable called tries
tries = 0
#defines the answer
ans = random.randint(1, max_num)
while True:
    try:
        guess = input("enter a number between 1 and " + str(max_num) + ": ")
        tries += 1

        if int(guess) < int(ans) and int(guess) > 0:
            print("too low! try again!")
        elif int(guess) > int(ans) and int(guess) < max_num:
            print("too high! try again!")
        elif int(guess) > max_num:
            print("please enter a number 1-" + str(max_num))
            tries -= 1
        elif int(guess) < 1:
            print("please enter a number 1-" + str(max_num))
            tries -= 1
        else:
            print("yay! you got it, the answer was " + str(ans))
            print("you got it in " + str(tries) + " tries!")
            break
    except ValueError:
        print("please enter a number")
        tries -=1

    