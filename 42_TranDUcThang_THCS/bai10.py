'''Bài 10: Viết hàm đệ quy tim_so_fibonacci(n) để tìm số Fibonacci thứ n trong dãy '''
def tim_so_fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return tim_so_fibonacci(n - 1) + tim_so_fibonacci(n - 2)
    