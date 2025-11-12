n = int(input("Nhập năm : "))
DK1 = (n % 400 == 0 or n % 4 == 0)
DK3 = (n % 100 != 0)
#1 * 0 = 0 => Cả 2 đều phải true
KQ = DK1 * DK3
print("1 : Năm Nhuận")
print("0 : Năm Không Nhuận")
print("Kết Quả : ", KQ)