dicne = {"chung": 3,
         "hung": 5,
         "van": 2,
         "thao": 3,
         "hoa":2}
phanchia = {}
for i in dicne:
    phanchia.update({dicne[i]: i})
for i in dicne:
    chia = dicne[i]
    if type(phanchia[chia]) is not list:
        phanchia[chia] = [i] # to list
    else:
        if i not in phanchia[chia]:
            phanchia[chia].append(i)
print(phanchia)