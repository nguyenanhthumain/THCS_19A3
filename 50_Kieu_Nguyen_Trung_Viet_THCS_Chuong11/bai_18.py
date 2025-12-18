n = int(input("Nhập số cặp key-value: "))

d = {}

i = 0
while i < n:
    key = input("Nhập key: ")
    value = int(input("Nhập value: "))
    d[key] = value
    i = i + 1

dao_nguoc = {}

keys = list(d)

i = 0
while i < len(keys):
    k = keys[i]
    v = d[k]
    dao_nguoc[v] = k
    i = i + 1

print("Dictionary ban đầu:", d)
print("Dictionary đảo ngược:", dao_nguoc)
