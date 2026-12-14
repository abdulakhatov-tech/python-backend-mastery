# Set

Sets are used to store multiple items in a single variable.

Set is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Tuple, and Dictionary, all with different qualities and usage.

A set is a collection which is unordered, unchangeable, and unindexed

**Note**: Set items are unchangeable, but you can remove items and add new items.

---

```python
fruits = {"apple", "orange", "banana", "cocount"}

print(dir(fruits)) # shows all the methods available for set data type
print(help(fruits)) # shows all the methods available for set data type with description
print(len(fruits)) # shows the length of the set
print('apple' in fruits) # checks if apple is in the set and returns true or false

fruits.add('grape') # adds grape to the set
fruits.remove('banana') # removes banana from the set
fruits.pop() # removes a random element from the set
fruits.discard('kiwi') # removes kiwi from the set if it exists, otherwise does nothing
fruits.clear() # clears the set
newFruits = fruits.copy() # creates a copy of the set
```

Example - 1 -> **True == 1**

```python
set1 = {'apple', True, 1}
print(set1) # {True, 'apple'}

set2 = {'apple', 1, True}
print(set2) # {1, 'apple'}
```

Example - 2 -> **set**

```python
fruits = set(('apple', 'banana', 'cherry'))
print(fruits) # {'apple', 'banana', 'cherry'}
```

Example - 3 -> **for in**

```python
fruits = set(('apple', 'banana', 'cherry'))

for fruit in fruits:
    print(fruit)
```

Example - 4 -> **in**

```python
fruits = set(('apple', 'banana', 'cherry'))

print('banana' in fruits) # True
```

## add()
- Adds an element to the set

    ```python
    fruits = {'apple', 'banana', 'cherry'}
    fruits.add('orange')

    print(fruits) # {'cherry', 'banana', 'orange', 'apple'}
    ```
- Try to add an element that already exists:

    ```python
    fruits = {"apple", "banana", "cherry"}

    fruits.add("apple")

    print(fruits) # {"apple", "banana", "cherry"}
    ```

## clear()
- Removes all elements in a set.

    ```python
    fruits = {"apple", "banana", "cherry"}

    fruits.clear()

    print(fruits) # {}
    ```

## copy()
- Copies the set.

    ```python
    fruits = {"apple", "banana", "cherry"}

    x = fruits.copy()

    print(x) # {"apple", "banana", "cherry"}
    ```

## difference()
- Returns a set that contains the difference between two sets.
- Meaning: The returned set contains items that exist only in the first set, and not in both sets.

    ```python
    x = {'apple', 'banana', 'cherry'}
    y = {'google', 'microsoft', 'apple'}

    z = x.difference(y)

    print(z) # {'banana', 'cherry'}
    ```

- As a shortcut, you can use the **-** operator instead of **difference()**.

    ```python
    x = {'apple', 'banana', 'cherry'}
    y = {'google', 'microsoft', 'apple'}

    z = x - y

    print(z) # {'banana', 'cherry'}
    ```

## difference_update()
- Removes the items that exist in both sets.
- The **difference_update()** method is different from the **difference()** method, because the **difference()** method returns a new set, without the unwanted items, and the **difference_update()** method removes the unwanted items from the original set.

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    x.difference_update(y)

    print(x) # {'banana', 'cherry'}
    ```
- As a shortcut, you can use the -= operator instead of **difference_update()**

    ```python
    a = {"apple", "banana", "cherry"}
    b = {"google", "microsoft", "apple"}

    a -= b

    print(a) # {'banana', 'cherry'}
    ```

## discard(value)
- Removes the specified item from the set.
- This method is different from the **remove()** method, because the **remove()** method will raise an error if the specified item does not exist, and the **discard()** method will not.

    ```python
    fruits = {'apple', 'banana', 'cherry'}

    fruits.discard('banana')
    fruits.discard('orange')

    print(fruits) # {'cherry', 'apple'}
    ```

## intersection(set1, set2, ...)
- Returns a set that contains the similarity between two or more sets.
- Meaning: The returned set contains only items that exist in both sets, or in all sets if the comporison is done with more than two sets.

    ```python
    x = {'apple', 'banana', 'cherry'}
    y = {'google', 'microsoft', 'apple'}

    z = x.intersection(y)

    print(z) # {'apple'}
    ```

- As a shortcut, you can use the **&** operator instead **intersection()**

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    z = x & y

    print(z) # {'apple'}
    ```

## intersection_update(set1, set2, ...)
- The **intersection_update()** method is different from the **intersection()** method, because the **intersection()** method returns a new set, without the unwanted items, and the **intersection_update()** method removes the unwanted items from the original set.

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    x.intersection_update(y)

    print(x) # {'apple'}
    ```

- As a shortcut, you can use the **&=** operator instead **intersection_update()**

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    x &= y

    print(x) # {'apple'}
    ```

## isdisjoint(set)
- Returns True if none of the items are present in both sets, otherwise it returns False.
- Return True if no items in set x is present in set y:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "facebook"}

    z = x.isdisjoint(y)

    print(z) # True
    ```

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    z = x.isdisjoint(y)

    print(z) # False
    ```

## issubset()
- Returns True if all items in the set exists in the specified set, otherwise it returns False.
- Return True if all items in set x are present in set y:

    ```python
    x = {"a", "b", "c"}
    y = {"f", "e", "d", "c", "b", "a"}

    z = x.issubset(y)

    print(z) # True
    ```

- Use **<=** as a shortcut instead of **issubset()**:

    ```python
    x = {"a", "b", "c"}
    y = {"f", "e", "d", "c", "b", "a"}

    z = x <= y

    print(z) # True
    ```

    ```python
    x = {"a", "b", "c"}
    y = {"f", "e", "d", "c", "b"}

    z = x.issubset(y)

    print(z) # False
    ```

## <
- Returns False even if all items in set x are present in set y:

    ```python
    x = {"a", "b", "c"}
    y = {"c", "b", "a"}

    z = x < y

    print(z) # False
    ```
- Returns True because all items of set x is present in the larger set y:

    ```python
    x = {"a", "b", "c"}
    y = {"f", "e", "d", "c", "b", "a"}

    z = x < y

    print(z)
    ```

## issuperset()
- Return True if all items set y are present in set x:

    ```python
    x = {"f", "e", "d", "c", "b", "a"}
    y = {"a", "b", "c"}

    z = x.issuperset(y)

    print(z) # True
    ```

- Use **>=** as a shortcut instead of **issuperset()**:

    ```python
    x = {"f", "e", "d", "c", "b", "a"}
    y = {"a", "b", "c"}

    z = x >= y

    print(z) # True
    ```

## >
- Returns False even if all items in set y are present in set x:

    ```python
    x = {"a", "b", "c"}
    y = {"c", "b", "a"}

    z = x > y

    print(z) # False
    ```

- Returns True because all items of the smaller set y is present in the set x:

    ```python
    x = {"a", "b", "c"}
    y = {"b", "a"}

    z = x < y

    print(z) # True
    ```

## pop()
- Remove a random item from the set:

    ```python
    fruits = {"apple", "banana", "cherry"}

    fruits.pop()

    print(fruits) # {'apple', 'cherry'}
    ```

- Return the removed element:

    ```python
    fruits = {"apple", "banana", "cherry"}

    x = fruits.pop()

    print(x) # banana
    ```

## remove(item)
- This method is different from the **discard()** method, because the **remove()** method will raise an error if the specified item does not exist, and the **discard()** method will not.
- Remove "banana" from the set:

    ```python
    fruits = {"apple", "banana", "cherry"}

    fruits.remove("banana")

    print(fruits) # {'apple', 'cherry'}
    ```

## symmetric_difference()
- Return a set that contains all items from both sets, except items that are present in both sets:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    z = x.symmetric_difference(y)

    print(z) # {'microsoft', 'cherry', 'banana', 'google'}
    ```

- Use **^** as a shortcut instead of **symmetric_difference()**:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    z = x ^ y

    print(z) # {'microsoft', 'cherry', 'banana', 'google'}
    ```

## symmetric_difference_update()
- Remove the items that are present in both sets, AND insert the items that is not present in both sets:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    x.symmetric_difference_update(y)

    print(x) # {'microsoft', 'cherry', 'banana', 'google'}
    ```

- Use **^=** as a shortcut instead of **symmetric_difference_update()**:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    x ^= y

    print(x) # # {'microsoft', 'cherry', 'banana', 'google'}
    ```

## union(set1, set2, ...)
- Return a set that contains all items from both sets, duplicates are excluded:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    z = x.union(y)

    print(z) # {'apple', 'banana', 'cherry', 'google', 'microsoft'}
    ```

- Use **|** as a shortcut instead of **union()**:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    z = x | y

    print(z) # {'apple', 'banana', 'cherry', 'google', 'microsoft'}
    ```

## update(set1, set2, ...)
- Insert the items from set y into set x:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    x.update(y)

    print(x) # {"apple", "banana", "cherry", "microsoft", "google"}
    ```

- Use **|=** as a shortcut instead of **update()**:

    ```python
    x = {"apple", "banana", "cherry"}
    y = {"google", "microsoft", "apple"}

    x |= y

    print(x) # {"apple", "banana", "cherry", "microsoft", "google"}
    ```