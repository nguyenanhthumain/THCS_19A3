d = eval(input())
new_d = {}
for k in d:
    if d[k] > 50:
        new_d[k] = d[k]
print(new_d)