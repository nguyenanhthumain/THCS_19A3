def la_so_hoan_hao(n):
    if n < 6: 
        return False
    sum_of_divisors = 1 
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            sum_of_divisors += i
            if i * i != n:
                sum_of_divisors += n // i
    
    return sum_of_divisors == n

