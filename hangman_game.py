import random
import hangman_art, hangman_words

wordbank = hangman_words.word_list
art = hangman_art.stages

random_word = random.choice(wordbank)

print(f" {hangman_art.logo} " )


for i in range(len(random_word)):
    print("_", end="") 
print('')

correct_guess = []

game_over = False
lives = 6
while not game_over and lives != 0:

    print(random_word) #Turn off when you are done developing

    user_choice_letter = input("Make a guess:  ").lower()

    display = ""

    if user_choice_letter in correct_guess:
        print(f"*** You have guesed '{user_choice_letter}' already*** guess again")

    #Logic  to check and append input
    # keeps record and shows the letter guessed 
    # in its corret position every time a new input is required
    for alphabet in random_word:
        if alphabet == user_choice_letter:
            display += alphabet
            correct_guess.append(alphabet)

        elif alphabet in correct_guess:
            display += alphabet

        else:
            display += "_"

    print(display) 

    if "_" not in display:
        game_over = True
        print(f""" You have guessed the word. \n ** {random_word} **\n ***** You won! ***** """)

    if user_choice_letter not in random_word:
        lives -= 1
        print(f" **** '{user_choice_letter}' is not in the secret word **** ")
        print(display)
        print(f"*** Remaining Lives: {lives}/6 ***")


        if lives == 0:
            game_over = True
            print(""" *** You Lose! *** """)

print(f"****GAME OVER****  ")      