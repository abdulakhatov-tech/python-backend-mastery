# Reduce

Doim **reduce** ni **functools** dan import qilib olishimiz kerak.

```python
from functools import reduce
```

### 1-misol: listdagi sonlar yig’indisini toping

```python
from functools import reduce

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = reduce(lambda acc, num: acc + num, nums)

print(result) # 55
```

### 2-misol: faktorialni toping: !4 = 123*4

```python
from functools import reduce

n = 3
result = reduce(lambda x, y: x * y, range(1, n + 1))

print(result) # 6
```

link - https://www.geeksforgeeks.org/reduce-in-python/