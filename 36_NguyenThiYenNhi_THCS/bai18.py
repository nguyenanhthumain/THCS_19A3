n = int(input("Số cặp key-value: "))
d = {}
for i in range(n):
    key = input("Key: ")
    value = input("Value: ")
    d[key] = value
dao = {}
for k in d:
    dao[d[k]] = k
print("Dictionary sau khi đảo:")
print(dao)
