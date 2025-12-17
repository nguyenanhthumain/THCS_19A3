# Nhap set A
n = int(input("Nhap so phan tu cua set A: "))
A = set()
for i in range(n):
    x = int(input())
    A.add(x)

# Nhap set B
m = int(input("Nhap so phan tu cua set B: "))
B = set()
for i in range(m):
    x = int(input())
    B.add(x)

# A - B
hieu_A_B = set()
for x in A:
    if x not in B:
        hieu_A_B.add(x)

# B - A
hieu_B_A = set()
for x in B:
    if x not in A:
        hieu_B_A.add(x)

# Giao A va B
giao = set()
for x in A:
    if x in B:
        giao.add(x)

# Hop A va B
hop = set()
for x in A:
    hop.add(x)
for x in B:
    if x not in hop:
        hop.add(x)

# In ket qua
print("A - B:", hieu_A_B)
print("B - A:", hieu_B_A)
print("A giao B:", giao)
print("A hop B:", hop)
