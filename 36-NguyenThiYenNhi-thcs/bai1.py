n = int(input("Nhập số n: "))
can = int(n**0.5)   
if can * can == n:
    print(n, "là số chính phương")
else:
    print(n, "không phải số chính phương")