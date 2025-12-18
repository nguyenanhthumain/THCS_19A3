oidoioi1 = {1, 2, 3, 4}
oidoioi2 = {4, 5, 6, 7}
dem1co2k = 0
dem2co1k = 0
demca2deuco = 0
for i in oidoioi1:
    if i in oidoioi2:
        dem1co2k += 1
for i in oidoioi2:
    if i in oidoioi1:
        dem2co1k += 1
for i in oidoioi1:
    if i in oidoioi2:
        demca2deuco += 1
print("Số phần tử của set 1 có trong set 2:", dem1co2k)
print("Số phần tử của set 2 có trong set 1:", dem2co1k)
print("Số phần tử chung của cả 2 set:", demca2deuco)
