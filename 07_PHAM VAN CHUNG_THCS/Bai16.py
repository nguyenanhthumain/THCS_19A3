n = "oidoioi"
# 3o, 3i, 1d
dem = 0
dicne = {}
for i in n:
    for j in n:
        if i == j:
            dem += 1
    dicne.update({i:dem})
    dem = 0
print(dicne)