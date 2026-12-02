import random
#read word form the text file
with open("words.txt", "r", encoding="utf-8") as file:
    words = [
        line.strip().lower()
        for line in file
        if line.strip().isalpha() and 4 <= len(line.strip()) <= 10
    ]
#Hangman darwing stages/ ASCII stage art
Hangman_stages = [
    r"""
    +---+
    |   |
        |
        |
        |
   ===========
   """,
   r"""
   +---+
   |   |
   o   |
       |
       |
   =========
   """,
   r"""
   +---+
   |   |
   o   |
   |   |
       |
  =========
  """,
  r"""
  +---+
  |   |
  o   |
 /|  |
      |
  ========
  """,
  r"""
  +---+
  |   |
  o   |
 /|\  |
      |
  ========
  """,
  r"""
  +---+
  |   |
  o   |
 /|\  |
 /     |
 ==========
 """,
 r"""
 +---+
 |   |
 o   |
/|\  |
/ \  |

========
"""
]

#Funcation to show the hidden words
def show_word(secret_word, guessed_letters):
    result = []
    for letter in secret_word:
        if letter in guessed_letters:
            result.append(letter.upper())
        else:
            result.append("_")
    return " ".join(result)
#game ka main funcation
def play_game():
    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6
    print("* Welcome to HANGMAN GAME! *")

    while wrong_guesses < max_attempts:
        print(Hangman_stages[wrong_guesses])
        print("word:", show_word(secret_word, guessed_letters))
        print("wrong attempts:", wrong_guesses, "/", max_attempts)
        print("guessed letters:", sorted(guessed_letters))

        if all(letter in guessed_letters for letter in secret_word):
            print("congratulations! you won!")
            print("The word was:", secret_word.upper())
            return
        guess = input("guess one letter:").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("you are already guessed letter!")
            continue
        guessed_letters.add(guess)

        if guess in secret_word:
            print("correct guess")
        else:
            wrong_guesses += 1
            print("wrong guess!")

    print(Hangman_stages[wrong_guesses])
    print("Game over!")
    print("The correct word is:", secret_word.upper())

play_game()                

