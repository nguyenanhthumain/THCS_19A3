n = int(input("Nhập số nguyên dương n: "))
luu = str(n)
tram = ""
for i in range(1, len(luu) + 1):
    tram += luu[-i]
if(str(n) == tram):
    print(f"{n} là số đối xứng")
else:
    print(f"{n} không phải là số đối xứng")