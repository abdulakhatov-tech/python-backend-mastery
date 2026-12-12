import random

word_list = ['apple', 'cherry', 'banana', 'pineapple']

word = random.choice(word_list)

guesses = set()

while True:
    display = ''

    for letter in word:
        if letter in guesses:
            display += letter
        else:
            display += '_'

    print(display)

    if '_' not in display:
        print("Siz yutdingiz!")
        break

    guess = input("Guess a letter: ").strip().lower()
    guesses.add(guess)

    if guess not in word:
        print('Wrong guess!')
    else:
        print("Correct guess")

    if len(guesses) == 10:
        print("You exceeded the number of tries!")
        break