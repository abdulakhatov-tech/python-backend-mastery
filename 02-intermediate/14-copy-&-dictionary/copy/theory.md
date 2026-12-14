# Shallow copy vs Deep copy

- **PyObject** strukturasi - Python'da har qanday data type'ni orqasida bitta struktura turadi degan edik.

## Shallow copy

```python
a = [1, 2, 3]
b = a

b.append(4)

print(a) # [1, 2, 3, 4]
print(b) # [1, 2, 3, 4]

# Chunki
print(id(a)) # 4344620480
print(id(b)) # 4344620480

print(id(a) == id(b)) # True
```

```python
a = [1, 2, 3]
b = a.copy()

b.append(4)

print(a) # [1, 2, 3]
print(b) # [1, 2, 3, 4]

# Chunki
print(id(a)) # 4379960768
print(id(b)) # 4380105472
print(id(a) == id(b)) # False
```

Lekin copy() metodidan foydalanganimizda ichki qismlarni deep copy qila olmaydi.

```python
a = [1, 2, 3, [4, 5]]
b = a.copy()

b[3].append(6)
b.append(7)

print(a) # [1, 2, 3, [4, 5, 6]]
print(b) # [1, 2, 3, [4, 5, 6], 7]

# Chunki
print(id(a)) # 4379960768
print(id(b)) # 4380105472
print(id(a) == id(b)) # False

# Lekin
print(id(a[3])) # 4306724288
print(id(b[3])) # 4306724288
print(id(a[3]) == id(b[3])) # True

```

## Deep copy

```python
from copy import deepcopy

a = [1, 2, 3, [4, 5]]
b = deepcopy(a)

b[3].append(6)
b.append(7)

print(a) # [1, 2, 3, [4, 5]]
print(b) # [1, 2, 3, [4, 5, 6], 7]

# Chunki
print(id(a)) # 4379960768
print(id(b)) # 4380105472
print(id(a) == id(b)) # False

# Bu ham to'g'ri ishlayabdi
print(id(a[3])) # 4317813504
print(id(b[3])) # 4318441600
print(id(a[3]) == id(b[3])) # False
```

![Shallow Copy vs Deep Copy](../images/copy.png)

![Memory Management](../images/memory-management.png)