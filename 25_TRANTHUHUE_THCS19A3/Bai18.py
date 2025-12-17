n = int(input("Nhập số cặp key-value: "))

tu_dien = {}

# Nhập dictionary ban đầu
for i in range(n):
    key = int(input("Nhập key: "))
    value = int(input("Nhập value: "))
    tu_dien[key] = value

# Đảo ngược dictionary
tu_dien_dao = {}

for key in tu_dien:
    value = tu_dien[key]
    tu_dien_dao[value] = key

# In kết quả
print("Dictionary ban đầu:", tu_dien)
print("Dictionary sau khi đảo:", tu_dien_dao)
