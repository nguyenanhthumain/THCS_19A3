n = int(input("Nhập số lượng phần tử trong dictionary: "))

dic = {}
for i in range(n):
    key = input("Nhập key: ")
    value = input("Nhập value: ")
    dic[key] = value

dao_nguoc = {}
for key in dic:
    dao_nguoc[dic[key]] = key

print("Dictionary sau khi đảo ngược:")
for key in dao_nguoc:
    print(key, ":", dao_nguoc[key])