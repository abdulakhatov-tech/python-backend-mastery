# For loop

1 - sikl turi: **for sikli**

- **break** - siklni to'xtatadi
- **continue** - siklni keyingi elementga o'tkazib yuboradi.

2 - sikl turi: **while**
  

---
A **for** loop is used for interating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string)

This is less like the **for** keyword in other programming languages, and works more like an iterator method as found in other object-oriented programming languages.

```python
mevalar = ['olma', 'anor', 'uzum', 'banan', 'gilos']

for meva in mevalar:
    if meva == 'anor':
        continue

    print(f"{meva} mevasi")
    print(f"{meva} ni olamiz")

    if meva == 'banan':
        break
```

```python
for i in range(1, 10):
    print(i)
```

```python
for i in range(1, 10, 2):
    print(i)
```

```python
for i in range(10, 1, -1): # reversed
    print(i)
```

```python
for i in reversed(range(1, 10)):
    print(i)
```

Example

```python
m = ['a', 'b', 'c', 'd', 'e', 'a', 'b', 'c']
natija = []

for i in m:
    if i not in natija:
        natija.append(i)

print(natija)
```