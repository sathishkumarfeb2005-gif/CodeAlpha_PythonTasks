import random

# List of words
words = ["apple", "python", "banana", "laptop", "flower"]

# Choose random word
secret_word = random.choice(words)

# Create hidden word
display = []

for letter in secret_word:
    display.append("_")

attempts = 6
guessed_letters = []

print("=== Welcome to Hangman ===")

while attempts > 0:

    print("\nWord:", " ".join(display))
    print("Attempts Left:", attempts)
    print("Guessed Letters:", guessed_letters)

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue

    # Duplicate guess
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    found = False

    # Check letter
    for i in range(len(secret_word)):
        if secret_word[i] == guess:
            display[i] = guess
            found = True

    if found:
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong!")

    # Win
    if "_" not in display:
        print("\nCongratulations! You guessed the word.")
        print("Word:", secret_word)
        break

# Lose
if attempts == 0:
    print("\nGame Over!")
    print("The word was:", secret_word)