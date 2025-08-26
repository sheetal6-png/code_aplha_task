import random

def hangman():
    # Small list of 5 predefined words
    words = ["apple", "banana", "cherry", "grape", "orange"]
    word = random.choice(words)  #randomly choose one word

    guessed_word = ["_"] * len(word)  # create blanks for the word
    attempts_left = 6  # only 6 incorrect guesses allowed
    guessed_letters = []  # track guessed letters

    print("Welcome to Hangman!")
    print("You have 6 chances to guess the word.")
    print("Word to guess: ", " ".join(guessed_word))

    # Main game loop
    while attempts_left > 0 and "_" in guessed_word:
        guess = input("Guess a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter (a-z).")
            continue
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter. Try again.")
            continue

        guessed_letters.append(guess)

        # Check if guess is correct
        if guess in word:
            print(f"✅ Good job! '{guess}' is in the word.")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
        else:
            attempts_left -= 1
            print(f"❌ Wrong guess! You have {attempts_left} attempts left.")

        print("Word so far: ", " ".join(guessed_word))
        print("Guessed letters: ", ", ".join(guessed_letters))

    # Game result
    if "_" not in guessed_word:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Game over! The word was:", word)

#Run the game
hangman()
