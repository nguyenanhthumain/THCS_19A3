n = int(input("Nhập số phần tử của A: "))
A = []
i = 0
while i < n:
    x = int(input("Nhập phần tử A: "))
    A = A + [x]
    i = i + 1

m = int(input("Nhập số phần tử của B: "))
B = []
i = 0
while i < m:
    x = int(input("Nhập phần tử B: "))
    B = B + [x]
    i = i + 1

A_tru_B = []
i = 0
while i < n:
    ton_tai = False
    j = 0
    while j < m:
        if A[i] == B[j]:
            ton_tai = True
        j = j + 1
    if ton_tai == False:
        A_tru_B = A_tru_B + [A[i]]
    i = i + 1

B_tru_A = []
i = 0
while i < m:
    ton_tai = False
    j = 0
    while j < n:
        if B[i] == A[j]:
            ton_tai = True
        j = j + 1
    if ton_tai == False:
        B_tru_A = B_tru_A + [B[i]]
    i = i + 1

giao = []
i = 0
while i < n:
    j = 0
    while j < m:
        if A[i] == B[j]:
            giao = giao + [A[i]]
        j = j + 1
    i = i + 1

hop = []
i = 0
while i < n:
    hop = hop + [A[i]]
    i = i + 1

i = 0
while i < m:
    ton_tai = False
    j = 0
    while j < len(hop):
        if B[i] == hop[j]:
            ton_tai = True
        j = j + 1
    if ton_tai == False:
        hop = hop + [B[i]]
    i = i + 1

print("A - B:", A_tru_B)
print("B - A:", B_tru_A)
print("A giao B:", giao)
print("A hợp B:", hop)
