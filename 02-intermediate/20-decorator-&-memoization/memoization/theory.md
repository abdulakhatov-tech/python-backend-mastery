# Memoization

**Memoization** - Dasturni tezligini oshirish uchun ishlatiladigan dasturlash texnologiyasi.

Lotin tilidagi memorandum - "Eslab qolinish" so'zidan olingan.

```python
def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)
for i in range(6):
    print(fib(i), end=" ")
# Output
# 0 1 1 2 3 5
```

```python
def memoize(f):
    memo = {}
    def memoized_func(n):
        if n not in memo:
            memo[n] = f(n)
        return memo[n]
    return memoized_func
```

```python
fib = memoize(fib)
fib(30) # Output is 832040
```