from words import get_random_word
from hangman import play_hangman

def main():

    score = 0

    while True:

        word = get_random_word()

        result = play_hangman(word)

        if result:
            score += 1

        print("\nYour score:", score)

        play_again = input("\nPlay again? (y/n): ").lower()

        if play_again != "y":
            print("\nThanks for playing! Final Score:", score)
            break

if __name__ == "__main__":
    main()