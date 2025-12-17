n = int(input("Nhap so cap key-value: "))

d = {}

# Nhap dictionary
for i in range(n):
    key = input("Nhap key: ")
    value = int(input("Nhap value: "))
    d[key] = value

# Loc dictionary
d_loc = {}

for key in d:
    if d[key] > 50:
        d_loc[key] = d[key]

# In ket qua
print("Dictionary sau khi loc (value > 50):")
print(d_loc)
