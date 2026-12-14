# Map

### 1-misol: sonlarni integerga o'tkazing

1-usul:

```python
str_nums = ["4", "8", "6", "5", "3", "2", "8", "9", "2", "5"]

nums = []

for num in str_nums:
    nums.append(int(num))

print(nums) # [4, 8, 6, 5, 3, 2, 8, 9, 2, 5]
```

2-usul:

```python
str_nums = ["4", "8", "6", "5", "3", "2", "8", "9", "2", "5"]

nums = map(int, str_nums)

print(nums) # [4, 8, 6, 5, 3, 2, 8, 9, 2, 5]
```

3-usul:

```python
str_nums = ["4", "8", "6", "5", "3", "2", "8", "9", "2", "5"]

nums = map(lambda x: int(x), str_nums)

print(list(nums)) # [4, 8, 6, 5, 3, 2, 8, 9, 2, 5]
```

### 2-misol: sonlarni kvadratga ko'taring

```python
nums = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x ** 2, nums))

print(squares) # [1, 4, 9, 16, 25]
```

### 3-misol: listdagi elementlarni mos indexi bo'yicha ayiring.

```python
list_1 = [2, 4, 6]
list_2 = [1, 3, 5]

result = list(map(lambda x, y: x - y, list_1, list_2))

print(result) # [1, 1, 1]
```

### 4-misol: listdagi elementlarni katta harfga o’tkazing

```python
string_it = ["processing", "strings", "with", "map"]

# 1-usul
result = list(map(lambda x: x.upper(), string_it))

# 2-usul
result = list(map(str.upper(), string_it))

print(result) # ['PROCESSING', 'STRINGS', 'WITH', 'MAP']
```