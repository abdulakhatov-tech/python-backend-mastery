# lambda

### 1-misol

```python
f = lambda a: a * 2

def f(a):
    return a * 2
```

### 2-misol: 3 ta son yig'indisini toping

```python
# 1-usul
summa = lambda a, b, c: a + b + c
result = summa(1, 2, 3)

print(result) # 6

# 2-usul
result = (lambda a, b, c: a + b + c)(1, 2, 3)

print(result) # 6

# 3-usul
def summa(a, b, c):
    return a + b + c

result = summa(1, 2, 3)
print(result) # 6
```