import random
import hangman_words
import hangman_art

# Setting up the game variables
num_of_lives = 6
random_word = random.choice(hangman_words.word_list)
#print(random_word)     # For testing purposes
game_over = False
guessed_letters = []

# Display Hangman game banner
print(hangman_art.logo)

# Display the hint
display = ["_" for _ in random_word]
print("\nWord to guess: " + "".join(display))

# Game logic
while not game_over:
    # Display the number of lives left
    print(f"\n**************************** {num_of_lives}/6 LIVES LEFT ****************************")

    # Get player guess
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print(f"You have already guessed the letter '{guess}'. Try again.")
        continue

    guessed_letters.append(guess)

    # Update the display to reflect correct letters
    for i, letter in enumerate(random_word):
        if letter == guess:
            display[i] = guess
            
    print("Word to guess: " + "".join(display))
    print("Guessed letters: " + ", ".join(guessed_letters))

    # Updates the variables when the guess is wrong
    if guess not in random_word:
        if num_of_lives > 1:
            num_of_lives -= 1
            print(f"You have guessed '{guess}', that's not in the word. You have lost a life.")
        else:
            game_over = True
            num_of_lives = 0
            print(f"******* The correct word was: {random_word}. YOU LOSE *******")
    
    # Check if the player wins
    if "_" not in display:
        game_over = True
        print("**************************** YOU WIN ****************************")
    
    print(hangman_art.stages[num_of_lives])
