import random

# List of predefined words
words = [
    "python",
    "computer",
    "keyboard",
    "developer",
    "internship"
]

# Select a random word
secret_word = random.choice(words)

# Create blank display
display = ["_"] * len(secret_word)

# Variables
wrong_guesses = 0
max_wrong_guesses = 6
guessed_letters = []

print("=" * 40)
print("🎮 Welcome to Hangman Game 🎮")
print("=" * 40)

# Main game loop
while "_" in display and wrong_guesses < max_wrong_guesses:

    print("\nWord: ", " ".join(display))
    print(f"Wrong Guesses Left: {max_wrong_guesses - wrong_guesses}")
    print("Guessed Letters:", " ".join(guessed_letters))

    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only one alphabet.")
        continue

    # Check duplicate guess
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in secret_word:
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
        print("✅ Correct Guess!")

    # Wrong guess
    else:
        wrong_guesses += 1
        print("❌ Wrong Guess!")

# Game Result
print("\n" + "=" * 40)

if "_" not in display:
    print("🎉 Congratulations!")
    print("You guessed the word:", secret_word)
else:
    print("😢 Game Over!")
    print("The correct word was:", secret_word)

print("=" * 40)