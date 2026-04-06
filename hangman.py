

hang_phrase = "hangman"
hang_phrase_list = list(hang_phrase)
guessed_letters = []
attempts = 6
# Main game loop: repeatedly ask the user to guess a letter
while True:
    # Prompt the user for a letter guess
    guess = input("Guess a letter: ")
    # Check if the guessed letter is in the phrase and not already guessed
    if guess in hang_phrase_list and guess not in guessed_letters:
        print("Correct!")
        guessed_letters.append(guess)
        if all(letter in guessed_letters for letter in hang_phrase_list):
            print("Congratulations! You guessed the word.")
            break
    else:
        print("Wrong!")
        attempts -= 1
        print(f"Attempts left: {attempts}")
        if attempts == 0:
            print("Game over! The word was:", hang_phrase)
            break