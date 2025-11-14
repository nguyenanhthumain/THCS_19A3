kwh = float(input("Nhập số kWh đã tiêu thụ: "))
if kwh <= 100:
    tien = kwh * 1678
elif kwh <= 200:
    tien = 100 * 1678 + (kwh - 100) * 1734
elif kwh <= 300:
    tien = 100 * 1678 + 100 * 1734 + (kwh - 200) * 2014
else:
    tien = 100 * 1678 + 100 * 1734 + 100 * 2014 + (kwh - 300) * 2500
print("Số tiền điện phải trả là:", tien)

