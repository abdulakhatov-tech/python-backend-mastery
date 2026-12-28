# Database (SQL & NoSQL, RDBMMS, SQLite, CREATE TABLE, INSERT, SELECT, WHERE)

Tutorial:  

https://www.sqlitetutorial.net/sqlite-cheat-sheet/

![SQLITE](images/image.png)

## 1. Database yaratish:

```sql
CREATE TABLE city (
    "id" INTEGER PRIMARY KEY NOT NULL UNIQUE AUTOINCREMENT,
    "city" TEXT NOT NULL, 
    "country" TEXT NOT NULL,
    "postcode" TEXT NOT NULL
)
```

## 2. Database'ga ma'lumot qo'shish:

```sql
INSERT INTO city (city, country, postcode)
VALUES("Tashkent", "Uzbekistan", 11111)
```

## 3. Database'dan ma'lumotni olish:

```sql
SELECT city FROM city;
```

## 4. Shart operatori - WHERE:

```sql
SELECT city, country, postcode 
FROM city
WHERE country == "Uzbekistan";
```

## 4. Ustun nomlarini o'zgartirgan holda olish - as:

```sql
SELECT city as City, country as Country, postcode as Postcode 
FROM city
WHERE country == "Uzbekistan";
```

https://www.sqlitetutorial.net/sqlite-where/


![Quiz test](images/image-1.png)