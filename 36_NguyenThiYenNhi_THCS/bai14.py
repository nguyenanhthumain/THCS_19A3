n = int(input("Số phần tử A: "))
A = []
for i in range(n):
    A.append(int(input()))

m = int(input("Số phần tử B: "))
B = []
for i in range(m):
    B.append(int(input()))

A_tru_B = []
for x in A:
    if x not in B:
        A_tru_B.append(x)

B_tru_A = []
for x in B:
    if x not in A:
        B_tru_A.append(x)

giao = []
for x in A:
    if x in B:
        giao.append(x)

hop = []
for x in A:
    if x not in hop:
        hop.append(x)
for x in B:
    if x not in hop:
        hop.append(x)

print("A - B:", A_tru_B)
print("B - A:", B_tru_A)
print("Giao:", giao)
print("Hợp:", hop)
