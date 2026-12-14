# Filter

### 1-misol: numbers’dan toq sonlarni olish

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = list(filter(lambda x: x % 2 != 0, numbers))

print(result) # [1, 3, 5, 7, 9]
```