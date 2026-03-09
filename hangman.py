from hangman_art import stages

def play_hangman(word):

    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    word_display = ["_"] * len(word)

    print("\n🎮 Welcome to Hangman!")

    while incorrect_guesses < max_attempts and "_" in word_display:

        print(stages[incorrect_guesses])

        print("Word:", " ".join(word_display))
        print("Attempts left:", max_attempts - incorrect_guesses)

        guess = input("Enter a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter ONE letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:

            print("✅ Correct!")

            for i in range(len(word)):
                if word[i] == guess:
                    word_display[i] = guess

        else:

            print("❌ Wrong guess!")
            incorrect_guesses += 1
            print(stages[incorrect_guesses])

    # Game result
    if "_" not in word_display:
        print("\n🎉 Congratulations! You guessed the word:", word)
        return True
    else:
        print(stages[0])
        print("\n💀 Game Over! The word was:", word)
        return False