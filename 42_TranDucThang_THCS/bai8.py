# bài 8
can_nang = float(input("Nhập cân nặng (kg): "))
chieu_cao = float(input("Nhập chiều cao (m): "))


bmi = can_nang / (chieu_cao * chieu_cao)

print(f"Chỉ số BMI của bạn là: {bmi:.2f}")