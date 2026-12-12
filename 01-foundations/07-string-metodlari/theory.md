# String metodlari

### 1. capitalize()
- Converts the first character to upper case

    ```python 
    txt1 = 'assalomu alaykum'

    print(txt1.capitalize()) # Assalomu alaykum
    ```

### 2. casefold() & lower()
- Converts string to lower case

    ```python
    txt2 = 'Assalomu Alaykum'

    print(txt2.lower()) # assalomu alaykum
    print(txt2.casefold()) # assalomu alaykum
    ```

### 3. count()
- Returns the number of times a specified value occurs in a string

    ```python
    txt3 = 'Assalomu alaykum'

    print(txt3.count('a')) # 3
    ```

### 4. encode()
- Returns an encoded version of the string

    ```python
    txt4 = 'My name is Ståle'

    print(txt4.encode()) # b'My name is St\xc3\xa5le'
    ```

### 5. endswith()
- Return true if the string ends with the specified value

    ```python
    txt5 = 'Assalomu alaykum'

    print(txt5.endswith('m')) # True
    print(txt5.endswith('n')) # False
    ```

### 6. expandtabs()
- Sets the tab size of the string

    ```python
    txt6 = "H\te\tl\tl\to"

    print(txt6.expandtabs(1)) # H e l l o
    print(txt6.expandtabs(2)) # H e l l o
    print(txt6.expandtabs(3)) # H  e  l  l  o
    ```

### 7. find() & rfind()
- Search the string for a specified value and returns the position of where it was found. If no value found, then returns -1

    ```python
    txt7 = 'Assalomu alaykum'

    print(txt7.find('alay')) # 9 -> index
    print(txt7.rfind('alay')) # 9 -> index
    print(txt7.find('akay')) # -1 -> not found
    ```

### 8. format()
- Formats specified values in a string

    ```python
    txt8 = "My name is {name}. I'm {age} years old."
    txt8_2 = "My name is {0}. I'm {1} years old."
    txt8_3 = "My name is {}. I'm {} years old."
    txt8_4 = "For only ${price:2f} dollors!"

    print(txt8.format(name='Jack', age=20)) # My name is Jack. I'm 20 years old.
    print(txt8_2.format('Jack', 20)) # My name is Jack. I'm 20 years old.
    print(txt8_3.format('Jack', 20)) # My name is Jack. I'm 20 years old.
    print(txt8_3.format('Jack', 20)) # My name is Jack. I'm 20 years old.
    print(txt8_4.format(price=49)) # My name is Jack. I'm 20 years old.
    ```

### 9. format_map()
- format_map() - Formats specified values in a string

    ```python
    myvars = {"name": "Jack", "age": 30}
    txt9 = "My name is {name}. I'm {age} years old."

    print(txt9.format_map(myvars)) # My name is Jack. I'm 30 years old.
    ```

### 10. index() & rindex()
- Search the string in a specified value and return the position of where it was found. If it can't find, it gives ValueError

    ```python
    txt10 = 'Hello, welcome to my world.'

    print(txt10.index("welcome")) # 7
    print(txt10.index("velcome")) # ValueError: substring not found
    ```

### 11. isalnum()
- Returns True if all characters in the string are alphanumeric (alphabet letters (a-z) and numbers (0-9))

    ```python
    txt11 = "Company11"
    txt11_2 = "Company11&"

    print(txt11.isallnum()) # True
    print(txt11_2.isallnum()) # False
    ```

### 12. isalpha()
- Returns True if all characters in the string are in the alphabet (alphabet letters (a-z))

    ```python
    txt12 = "CompanyX"
    txt12_2 = "Company10"

    print(txt12.isalpha()) # True
    print(txt12_2.isalpha()) # False
    ```

### 13. isascii()
- Returns True if all characters in the string are ascii characters (a-z)


    ```python
    txt13 = 'Company123'
    txt13_2 = "10"
    
    print(txt13.isascii()) # True
    print(txt13_2.isascii()) # True
    ```

### 14. isdecimal()
- Returns True if all the characters are decimals (0-9)

    ```python
    txt14 = '123'
    txt14_2 = '123s'

    print(txt14.isdecimal()) # True
    print(txt14_2.isdecimal()) # False
    ```

### 15. isdigit()
- Returns True if all the characters are digits, otherwise False.

    ```python
    txt15 = '10'
    txt15_2 = '10.2'

    print(txt15.isdigit()) # True
    print(txt15_2.isdigit()) # False
    ```

### 16. isidentifier()
- Returns True if the string is a valid indentifier, otherwise False.

    ```python
    txt16 = "demo"
    txt16_2 = "_demo"
    txt16_3 = "1demo"

    print(txt16.isidentifier()) # True
    print(txt16_2.isidentifier()) # True
    print(txt16_3.isidentifier()) # False
    ```

### 17. islower() & isupper()
- Returns True if all the characters are in lower case, otherwise False.
- returns True if all the characters are in upper case, otherwise False.

    ```python
    txt17 = "hello world!"
    txt17_2 = "HELLO WORLD!"

    print(txt17.islower()) # True
    print(txt17_2.isupper()) # True
    ```

### 18. isnumeric()()
- Returns True if all the characters are numeric (0-9), otherwise False.

    ```python
    txt19 = "112342"
    txt19_2 = "112342sdfsd"
    txt19_3 = "-1"
    txt19_4 = "1.5"

    print(txt19.isnumeric()) # True
    print(txt19_2.isnumeric()) # False
    print(txt19_3.isnumeric()) # False
    print(txt19_4.isnumeric()) # False
    ```

### 19. isprintable()
- Returns True if all the characters are printable, otherwise False.
- Example of none printable character can be carriage return and line feed.

    ```python
    txt20 = "Hello! Are you #1?"
    txt20_2 = "Hello!\n Are you #1?"

    print(txt20.isprintable()) # True
    print(txt20_2.isprintable()) # False
    ```

### 20. isspace()
- Returns True if all the characters in a string are whitespaces, otherwise False.

    ```python
    txt21 = " "
    txt21_2 = ""

    print(txt21.isspace()) # True
    print(txt21_2.isspace()) # False
    ```

### 21. istitle()
- Returns True if all words in a text start with a upper case letter, AND the rest of the word are lower case letters, otherwise False. Symbols and numbers are ignored.

    ```python
    txt22 = "Hello Jack! Welcome To Paris!"
    txt22_2 = "Hello Jack! Welcome to Paris!"

    print(txt22.istitle()) # True
    print(txt22_2.istitle()) # False
    ```

### 22. join()
- Takes all items in an iterable and joins them into one string.

    ```python
    mySkills = ['Html', 'Css', 'JavaScript', 'TypeScript']
    txt22 = ', '.join(mySkills)

    print(txt22) # HTML, CSS, JavaScript, TypeScript
    ```

### 23. ljust() & rjust()
- Returns a left justified version of the string
- Returns a right justified version of the string

    ```python
    txt23 = "banana"
    print(txt23.ljust(20), "my favorite fruit.") # banana               my favorite fruit.

    txt23_2 = "banana"
    print(txt23_2.rjust(20), "my favorite fruit.") #               banana my favorite fruit.

    ```

### 24. strip() & lstrip() & rstrip()
- Removes any leading, and trailing whitespaces.

    ```python
    txt26 = "        banana       "
    print(txt26.strip()) # banana
    print(txt26.lstrip()) # banana
    print(txt26.rstrip()) #         banana
    ```

### 25. maketrans()
- Returns a translation table to be used in translations

    ```python
    txt25 = "Hello Sam!"
    mytable = str.maketrans("S", "P")
    
    print(txt25.translate(mytable)) # Hello Pam!
    ```

### 26. partition() & rpartition()
- Searches for a specified string, and splits the string into a tuple containing three elements.

    ```python
    txt26 = "I could eat bananas all day"
    
    print(txt26.partition("bananas")) # ('I could eat ', 'bananas', ' all day')
    ```

### 27. replace()
- Replaces a specified phrase with another specified phrase.

    ```python
    txt29 = "I like bananas"
    print(txt29.replace("bananas", "apples")) # I like apples
    ```

### 28. split() & rsplit()
- Splits a string into a list.

    ```python
    txt28 = "Welcome to the jungle"
    txt28_2 = "Welcome, to, the, jungle"

    print(txt30.split()) # ['welcome', 'to', 'the', 'jungle']
    print(txt30_2.rsplit(', ')) # ['welcome', 'to', 'the', 'jungle']
    ```

### 29. splitlines()
- Splits a string into a list. The splitting is done at line breaks.

    ```python
    txt29 = "Thank you for the music\nWelcome to the jungle"
    print(txt29.splitlines()) # ['Thank you for the music', 'Welcome to the jungle']
    ```

### 30. startswith()
- Returns True if the string starts with the specified value, otherwise False.

    ```python
    txt30 = "Hello, welcome to my world."

    print(txt30.startswith('Hello')) # True
    ```

### 31. swapcase()
- Returns a string where all the upper case letters are lower case and vice versa.

    ```python
    txt33 = "Hello My name IS PetER"

    print(txt33.swapcase()) # hELLO mY NAME is pETer
    ```

### 32. title()
- Returns a string where the first character in every word is upper case. Like a header, or a title. 

    ```python
    txt34 = "Welcome to my world"

    print(txt34.title()) # Welcome To My World
    ```

### 33. translate()
- Returns a string where some specified characters are replaced with the character described in a dictionary, or in a mapping table.

    ```python
    mydict = {83: 80}
    txt35 = "Hello Sam!"
    print(txt35.translate(mydict)) # Hello Pam!
    ```

### 34. upper()
- Returns a string where all characters are in upper case.

    ```python
    txt36 = "Hello my friends"

    print(txt36.upper()) # HELLO MY FRIENDS
    ```

### 35. zfill()
- Adds zeros (0) at the beginning of the string, until it reaches the specified length

    ```python
    txt37 = "50"
    print(txt37.zfill(10)) # 0000000050
    ```

---

# ASCII TABLE
![alt text](images/image.png)