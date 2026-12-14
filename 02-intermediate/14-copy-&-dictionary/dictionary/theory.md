# Dictionary

**hash table -> dict**

**CRUD -> Create, Read, Update, Delete**

---

### 3 ways of creating dictionary

```python
d1 = {"ism": "Nodir", "yosh": 20}
d2 = dict(ism="Nodir", yosh=20)
d3 = dict([("ism", "Nodir"), ("yosh": 20)])

print(d1) # {'ism': 'Nodir', 'yosh': 20}
print(d2) # {'ism': 'Nodir', 'yosh': 20}
print(d3) # {'ism': 'Nodir', 'yosh': 20}
```

## Methods

```python
car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}  

car['color'] = 'white'

print(car) # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}
```

### clear()
- Removes all the elements from a dictionary

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    car.clear()

    print(car) # {}
    ```

### copy()
- Returns a copy of the specified dictionary

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.copy()

    print(x) # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

    print(id(x)) # 4375532288
    print(id(car)) # 4375117760

    print(id(car) == id(x)) # False
    ```

### fromkeys(keys, value)
- Returns a dictionary with the specified keys and the specified value.

    ```python
    x = ('key1', 'key2', 'key3')
    y = 0

    thisdict = dict.fromkeys(x, y)

    print(thisdict) # {'key1': 0, 'key2': 0, 'key3': 0}
    ```

    ```python
    x = ('key1', 'key2', 'key3')

    thisdict = dict.fromkeys(x)

    print(thisdict)

    print(thisdict) # {'key1': None, 'key2': None, 'key3': None}
    ```

### get(keyname, value=None)
- Return the value of the item with the specified key

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.get('model') # Mustang
    x = car.get('models') # None
    ```

- Try to return the value of an item that do not exist:

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.get('price', 15000) # 15000
    ```

### items()
- Returns a view object. The view object contains the key-value pairs of the dictionary, as tuples in a list.

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.items()

    print(x) # dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964)])
    ```

### keys()
- Return a view object. The view object contains the keys of the dictionary, as a list.

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.keys()

    print(x) # dict_keys(['brand', 'model', 'year'])
    ```

### pop(keyname, defaultValue)
- Removes the specified item from the dictionary

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.pop('model', "It doesn't exist") 

    print(x) # Mustang
    print(car) # {'brand': 'Ford', 'year': 1964}
    ```

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.pop('models', "It doesn't exist")

    print(x) # It doesn't exist
    print(car) # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}
    ```

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.pop('models')

    print(x) # KeyError: 'models's'
    print(car) # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}
    ```

### popitem()
- Removes the item that was last inserted into the dictionary.

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    car.popitem()

    print(car) # {'brand': 'Ford', 'model': 'Mustang'}
    ```

- The removed item is the return value of the popitem() method:

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.popitem()

    print(x) # ('year', 1964)
    print(car) # {'brand': 'Ford', 'model': 'Mustang'}
    ```

### setdefault(keyname, value)
- Returns the value of the item with the specified key.
- If the key does not exist, insert it as a new key, with the specified value, see example below, the return value will be the specified value.

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.setdefault('model', 'Bronco')

    print(x) # Mustang
    ```

- Get the value of the "color" item, if the "color" item does not exist, insert "color" with the value "white":

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.setdefault("color", "white")

    print(x) # white
    print(car) # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}
    ```

### update(iterable)
- Inserts the specified items to the dictionary.
- The specified items can be a dictionary, or an iterable object with key value pairs.

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    car.update({'color': 'white'})

    print(car) # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}
    ```

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    car.update({'year': 2000})

    print(car) # {'brand': 'Ford', 'model': 'Mustang', 'year': 2000}
    ```

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    car.update(
        [
            ('color', 'white')
        ]
    )

    print(car) # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}
    ```

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    car['year'] = 2000

    print(car) # {'brand': 'Ford', 'model': 'Mustang', 'year': 2000}
    ```

### values()
- Rethod returns a view object. The view object contains the values of the dictionary, as a list.

    ```python
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    x = car.values()

    print(x) # dict_values(['Ford', 'Mustang', 1964])
    ```

---
## Quiz Test

![Quiz Test](../images/quiz-test.png)