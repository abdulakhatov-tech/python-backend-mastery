CREATE TABLE "City" (
	"id"	INTEGER PRIMARY KEY NOT NULL UNIQUE  AUTOINCREMENT,
	"city"	TEXT NOT NULL,
	"country"	TEXT NOT NULL,
	"postcode"	TEXT NOT NULL,
);

INSERT INTO Jadval(ustun1,ustun2)
VALUES( qiymat1,	qiymat2);

SELECT ustun_1
FROM Jadval;

SELECT ustun_1, ustun_2, age
FROM Jadval WHERE age>20;

SELECT ustun_1 as ism, ustun_2 as familiya, age as yosh
FROM Jadval WHERE age>18 AND age<60;