import random
words = ["python", "hangman", "computer", "keyboard", "apple"]
word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6
won = False
print("Welcome to Hangman game! The word has " + str(len(word)) + " letters.")
while incorrect_guesses < max_incorrect:
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print("Word: " + display)
    print("Incorrect guesses: " + str(incorrect_guesses) + "/" + str(max_incorrect))
    if "_" not in display:
        won = True
        break
    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(guess)
    if guess in word:
        print("Correct!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
print("--- Game Over ---")
if won:
    print("You won! The word was " + word + " ")
else:
    print("You lost! The word was " + word + " ")