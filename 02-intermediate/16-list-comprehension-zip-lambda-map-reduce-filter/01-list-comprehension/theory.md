# List Comprehension

*[item for item in list if condition]*

```python
l = [1, 2, 3, 4, 5, 6, 7, 8, 9]

toqlar = []
juftlar = []

# 1-usul
for i in l:
    if i % 2 == 1:
        toqlar.append(i)

for j in l:
    if i % 2 == 0:
        juftlar.append(i)

# 2-usul
toqlar = [item for item in l if item % 2 == 1]
juftlar = [item for item in l if item % 2 == 0]

print(toqlar)
print(juftlar)
```

1-misol
- Faqat uchib ketiladigan shaharlar ro’yhatini shakllantirish

    ```python
    regions = [["Toshkent", "Buxoro"], ["Farg'ona", "Jizzax"], ["Jizzax", "Navoiy"], ["Andijon", "Farg'ona"],
            ["Samarqand", "Andijon"], ["Buxoro", "Samarqand"]]

    from_city = [item[0] for item in regions]

    print(from_city) # ['Toshkent', "Farg'ona", 'Jizzax', 'Andijon', 'Samarqand', 'Buxoro']
    ```