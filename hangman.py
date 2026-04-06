

hang_phrase = "hangman"
hang_phrase_list = list(hang_phrase)
#print(hang_phrase_list)
guess = input("Guess a letter: ")
while True:
    if guess in hang_phrase_list:
        print("Correct!")
    else:
        print("Wrong!")