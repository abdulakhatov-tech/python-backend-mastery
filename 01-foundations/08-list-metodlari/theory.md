# List metodlari

### 1. append()
- Appends an element to the end of the list.

    ```python
    # Example 1
    fruits = ['apple', 'banana', 'cherry']
    fruits.append('orange')

    print(fruits) # ['apple', 'banana', 'cherry', 'orange']

    # Example 2
    a = ['apple', 'banana', 'cherry']
    b = ["Ford", "BMW", "Volvo"]
    a.append(b)

    print(a) # ['apple', 'banana', 'cherry', ["Ford", "BMW", "Volvo"]]
    ```

### 2. clear()
- Removes all the elemnets from a list.

    ```python
    fruits = ['apple', 'banana', 'cherry', 'orange']
    fruits.clear()

    print(fruits) # []
    ```

### 3. copy()
- Returns a copy of the specified list.

    ```python
    fruits = ['apple', 'banana', 'cherry', 'orange']
    x = fruits.copy()

    print(x) # ['apple', 'banana', 'cherry', 'orange']

    print(id(fruits)) # 4348782080
    print(id(x)) # 4348926720
    ```

### 4. count()
- Return the number of elements with the specified value.

    ```python
    fruits = ['apple', 'banana', 'cherry']
    x = fruits.count('cherr')

    print(x) # 1
    ```

### 5. extend()
- Adds the specified list elements (or any iterable) to the end of the current list.

    ```python
    fruits = ['apple', 'banana', 'cherry']
    cars = ['Ford', 'BMW', 'Volvo']

    fruits.extend(cars)

    print(fruits) # ['apple', 'banana', 'cherry', 'Ford', 'BMW', 'Volvo']
    ```

### 6. index(el, start, end)
- Returns the position at the first occurrence of the specified value.
- The index() method only returns the first occurrence of the value.

    ```python
    # Example 1
    fruits = ['apple', 'banana', 'cherry']
    
    print(fruits.index('cherry')) # 2

    # Example 2
    fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango', 'orange', 'cherry']
    
    print(fruits.index('cherry', 4)) # 6
    ```

### 7. insert(pos, el)
- Inserts the specified value at the specified position

    ```python
    fruits = ['apple', 'banana', 'cherry']
    fruits.insert(1, "orange")

    print(fruits) # ['apple', "orange", 'banana', 'cherry']
    ```

### 8. pop(pos)
- Removes the element at the specified position and return it. If position not provided, then it removes the last element 

    ```python
    # Example 1
    fruits = ['apple', 'banana', 'cherry']

    fruits.pop(1)

    print(fruits) # ['apple', 'cherry']

    # Example 2
    fruits = ['apple', 'banana', 'cherry']

    fruits.pop()

    print(x) # ['apple', 'banana']

    # Example 3
    fruits = ['apple', 'banana', 'cherry']

    x = fruits.pop(1)

    print(x) # banana
    ```

### 9. remove(el)
- Removes the first occurrence of the element with the specified value.

    ```python
    fruits = ['apple', 'banana', 'cherry', 'banana']
    fruits.remove('banana')

    print(fruits) # ['apple', 'cherry', 'banana']
    ```

### 10. reverse()
- Reverses the sorting order of the elements.

    ```python
    fruits = ['apple', 'banana', 'cherry']
    fruits.reverse()

    print(fruits) # ['cherry', 'banana', 'apple']
    ```

### 11. sort(reverse=True|False, key=myFunc)
- Sorts the list ascending by default.
- You can also make a function to decide the sorting criteria(s).

    ```python
    # Example 1 
    cars = ['Ford', 'BMW', 'Volvo']
    cars.sort()

    print(cars) # ['BMW', 'Ford', 'Volvo']


    # Example 2
    cars = ['Ford', 'BMW', 'Volvo']
    cars.sort(reverse=True)

    print(cars) # ['Volvo', 'Ford', 'BMW']


    # Example 3
    cars = ['Ford', 'Mitsubishi', 'BMW', 'VW']
    
    cars.sort(key=lambda x: len(x))
    print(cars) # ['VW', 'BMW', 'Ford', 'Mitsubishi']

    cars.sort(reverse=True, key=lambda x: len(x))
    print(cars) # ['Mitsubishi', 'Ford', 'BMW', 'VW']
    ```