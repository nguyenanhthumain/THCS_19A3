n = int(input("Nhap so cap key-value: "))

d = {}

# Nhap dictionary ban dau
for i in range(n):
    key = input()
    value = input()
    d[key] = value

# Dao nguoc dictionary
dao_nguoc = {}

for key in d:
    value = d[key]
    dao_nguoc[value] = key

# In ket qua
print("Dictionary ban dau:")
print(d)

print("Dictionary dao nguoc:")
print(dao_nguoc)
