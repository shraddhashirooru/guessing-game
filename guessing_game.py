import random

def guessingGame():
    count = 0
    ranges=[(1,10),(1,30),(1,50),(1,100)]
    low,high=random.choice(ranges)
    ran_num=random.randint(low,high)


    print("Welcome to the number guessing game 🎮 !")
    print(f"I'm thinking of a number between {low} to {high}. Can you guess it?")

    while True:
        try:
            x = int(input("Enter a number: "))

            count+=1
            if x==ran_num:
                print(f"🎉Yayy! you guessed it in {count} tries!")
                restart=str(input("Do you want to play again? (Y/N): ").strip().upper())
                play(restart)
                break
            elif ran_num > x-2 and ran_num < x+2:
                print("Very close. Try again!")

            elif x>ran_num:
                print("Too high ⬆️! Try smaller number.")
            else:
                print("Too low ⬇️!. Try larger number")
        except Exception as e:
            print(f"⚠️{e}! Please enter a valid number")


def play(restart):
    if restart=="Y":
        guessingGame()
    elif restart=="N":
        print("Thanks for playing! Have a nice day. Bye👋.")
    else:
        print("Wrong input! ")
        restart=str(input("If you want to play this game again type 'Y' else 'N': ").strip().upper())
        play(restart)


if __name__=="__main__":
    guessingGame()
