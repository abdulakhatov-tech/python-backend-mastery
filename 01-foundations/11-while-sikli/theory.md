# While loop

### Example - 1

```python
sanoq = 0

while sanoq < 5:
    print("Hello world")
    sanoq += 1
```

### Example - 2

```python
while True:
    ism = input("ism: ").title()
    print(f"Hello, {ism}!")

    if ism == 'Doe':
        print("Ozbekcha ism emas!")
        break
```


### Example - 3

```python
users = {
    "Doe": "123",
    "John": "1234",
    "Ann": "123",
    "George": "123456"
}

while True:
    ism = input('ism: ').title()
    parol = input('parol: ').lower()

    if ism in users.keys() and parol:
        if users[ism] == parol:
            print("Ruxsat etildi! Xush kelibsiz!")
            break
        else:
            print("Xato, qayta urining!")
    else:
        print("Xato, qayta urining!")
```

### Example - 4

```python
g = [1,2,3,4,5,6,7,8,9]

def draw():
    print(f"""
        {g[0]} | {g[1]} | {g[2]}
        ---------
        {g[3]} | {g[4]} | {g[5]}
        ---------
        {g[6]} | {g[7]} | {g[8]}
    """)
draw()

def fn(option):
    while True:
        x = input(f'{option}=')

        if x.isdigit():
            x = int(x)
            if x < 10:
                if g[x-1] == 'x' or g[x-1] == '0':
                    print(f"Bu katak allaqachon '{g[x-1]}' egallangan")
                else:
                    g[x-1] = option
                    draw()
                    break
            else:
                print(f"{option} 1-9 oralig'idagi son bo'lishi kerak!")
        else:
            print(f"{option} 1-9 oralig'idagi son bo'lishi kerak!")
    
    if (g[0] == g[1] and g[1] == g[2]) or (g[3] == g[4] and g[4] == g[5]) or (g[6] == g[7] and g[7] == g[8]) or (g[0] == g[3] and g[3] == g[6]) or (g[1] == g[4] and g[4] == g[7]) or (g[2] == g[5] and g[5] == g[8]) or (g[0] == g[4] and g[4] == g[8]) or (g[2] == g[4] and g[4] == g[6]):
        print(f"{option} yutdi! Tamom")
        return True

while True:    
    if fn('x'):
        break
    elif fn('0'):
        break
```


### Example - 5

```python
import random

word_list = ['apple']

word = random.choice(word_list)

x = '_' * len(word)
print(x)
while True:
    guess = input("Guess a letter: ").strip().lower()

    if len(guess) != 1:
        print("Bitta harfdan iborat bo'lishi kerak!")
    elif not guess.isalpha():
        print("Faqat harf bo'lishi kerak!")
    elif guess in word:
        print("Correct guess")
        for index in range(len(word)):
            if word[index] == guess:
                x = [*x]
                x[index] = guess
                x = ''.join(x)
                print(x)
        
        if x == word:
            print(x)
            print('Congratulations, you guessed the word!')
            break
        else:
            print(x)
            print('Ops, you lose!')

    else:
        print("Incorrect guess")
```