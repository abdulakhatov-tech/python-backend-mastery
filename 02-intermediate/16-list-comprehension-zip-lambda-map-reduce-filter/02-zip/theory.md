# zip()

### 1-misol 
- ziplash

    ```python
    list_1 = ['ism', 'yosh', 'job']
    list_2 = ['Jack', 20, 'Director']

    zipped = zip(list_1, list_2)
    user = dict(zipped)

    print(zipped) # <zip object at 0x102d271c0>
    print(user) # {'ism': 'Akmal', 'yosh': 20, 'job': 'Director'}
    ```

    ```python
    lst_1 = ['ism', 'familiya', 'yosh']
    lst_2 = ['Akmal', 'Tohirov', 16]

    zipped = zip(lst_1, lst_2)
    user = list(zipped)

    print(user) # [('ism', 'Akmal'), ('familiya', 'Tohirov'), ('yosh', 16)]
    ```

- unziplash

    ```python
    list_1 = ['ism', 'yosh', 'job']
    list_2 = ['Jack', 20, 'Director']

    zipped = zip(list_1, list_2)

    lst_1, lst_2 = zip(*zipped)

    print(list(lst_1)) # ['ism', 'yosh', 'job']
    print(list(lst_2)) # ['Jack', 20, 'Director']
    ```

### 2-misol

```python
ustun_nomlari = ['name', 'salary', 'job']

qatorlar = [
	('Alice', 180_000, 'project manager'),
	('Bob', 99_000, 'data scients'),
	('Frank', 87_000, 'backend developer')
]

db = [dict(zip(ustun_nomlari, row)) for row in qatorlar]

print(db) 

# [
#     {'name': 'Alice', 'salary': 180000, 'job': 'project manager'}, 
#     {'name': 'Bob', 'salary': 99000, 'job': 'data scients'}, 
#     {'name': 'Frank', 'salary': 87000, 'job': 'backend developer'}
# ]
```