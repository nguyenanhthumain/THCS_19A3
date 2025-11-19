n = float(input("Nhập số tiền ban đầu : "))
a = float(input("Lãi xuất hàng năm : "))
b = a / 12
c = a / 4
print("Số tiền lãi một tháng : ", n * b)
print("Số tiền lãi hai quý : ", n * c * 2)
print("Số tiền lãi ba năm : ", n * a * 3)