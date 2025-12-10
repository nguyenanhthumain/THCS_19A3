def tim_so_fifibonacci(n):
    if n <= 1:
        return n
    return tim_so_fifibonacci(n - 1) + tim_so_fifibonacci(n - 2)
n = int(input("Nhập vào số n: "))
print(f"Số Fibonacci thứ {n} là: {tim_so_fifibonacci(n)}")