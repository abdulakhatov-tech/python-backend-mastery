ustun_nomlari = ['name', 'salary', 'job']

qatorlar = [
	('Alice', 180_000, 'project manager'),
	('Bob', 99_000, 'data scients'),
	('Frank', 87_000, 'backend developer')
]

db = [dict(zip(ustun_nomlari, row)) for row in qatorlar]

print(db)