n = int(input("Nhập số cặp key-value: "))

d = {}
for i in range(n):
    key = int(input("Nhập key: "))
    value = int(input("Nhập value: "))
    d[key] = value

dao_nguoc = {}

for key in d:
    value = d[key]
    dao_nguoc[value] = key

print("Dictionary ban đầu:")
print(d)

print("Dictionary sau khi đảo:")
print(dao_nguoc)
