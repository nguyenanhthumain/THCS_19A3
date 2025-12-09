def tim_so_fibonacci(n):
    # Điều kiện dừng
    if n <= 1:
        return n
    # Gọi đệ quy để tính 2 số trước đó
    return tim_so_fibonacci(n - 1) + tim_so_fibonacci(n - 2)


# Ví dụ sử dụng
print(tim_so_fibonacci(0))  # 0
print(tim_so_fibonacci(1))  # 1
print(tim_so_fibonacci(6))  # 8 (vì dãy: 0,1,1,2,3,5,8,...)
