# Recursion & Tim sort & Quick sort

- Rekursiya - sikl aylanishining o'ziga xos usuli bo'lib, o'zini o'zi chaqiradigan funksiyadir.

### 1-misol

```python
def factorial(n):
    if n == 1: # base condition
        return 1
    else:
        return n * factorial(n - 1) # recursive call

print(factorial(5)) # Output: 120
```

![Factorial](images/factorial.png)

### 2-misol

```python
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

fibonacci(5)
```

![Fibonacci](images/fibonacci.png)

### Rekursiya'ni tezlashtirish uchun biz **cache** dan foydalansak bo'ladi.

```python
def fibonacci(n, cache={}): # cache ={2:1, 4:3}
    if n in cache:
        return cache[n]

    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

    cache[n] = result
    return result

print(fibonacci(50)) # 12586269025
```


## Tim sort
- Xotira tomonlama yaxshi

    ```python
    arr = [4, 1, 6, 2, 3, 7]
    arr.sort()
    print(arr)
    ```

## Quick sort
- Xotiradan yaxshigina joy yeyishi mumkin

    ```python
    def quick_sort(lst):
        if len(lst) <= 1:
            return lst
        else:
            pivot = lst[0]
            left = [x for x in lst[1:] if x <= pivot]
            right = [x for x in lst[1:] if x > pivot]
            return quick_sort(left) + [pivot] + quick_sort(right)

    arr = [4, 1, 6, 2, 3, 7]
    print(quick_sort(arr)) # [1, 2, 3, 4, 6, 7]
    ```

![Quick Sort](images/quick-sort.png)

![Quick Sort Recursion Tree](images/quick-sort-recursion-tree.png)

---

## Quiz Test

![Quiz Test](images/quiz-test.png)