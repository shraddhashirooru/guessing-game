# 🎮 Number Guessing Game

A fun Python number guessing game where the computer picks a random number, and you try to guess it!
The game gives hints if your guess is too high, too low, or very close to the actual number.

## Features:

- Random difficulty levels with different number ranges:
- 1 - 10, 1 - 30, 1 - 50, 1 - 100, 1 - 100
- Hints when your guess is very close
- Option to play again without restarting the program
- Input validation to handle non-numeric inputs

## How to run:

1. Clone repository
   
```
git clone https://github.com/shraddhashirooru/guessing-game.git
cd guessing-game
```
2. Run the script

```
python guessing_game.py
```

## Example Gameplay

```
Welcome to the number guessing game 🎮 !
I'm thinking of a number between 1 to 30. Can you guess it?
Enter a number: 20
Too high ⬆️! Try smaller number.
Enter a number: 10
Too low ⬇️!. Try larger number
Enter a number: 15
🎉Yayy! you guessed it in 3 tries!
Do you want to play again? (Y/N): y
Welcome to the number guessing game 🎮 !
I'm thinking of a number between 1 to 30. Can you guess it?
Enter a number: 10
Too low ⬇️!. Try larger number
Enter a number: 20
Too high ⬆️! Try smaller number.
Enter a number: 15
Too high ⬆️! Try smaller number.
Enter a number: 13
Very close. Try again!
Enter a number: 12
🎉Yayy! you guessed it in 5 tries!
Do you want to play again? (Y/N): N
Thanks for playing! Have a nice day. Bye👋.
```
## Tech stack
Python 3.x
   


