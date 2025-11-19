def is_prime(k):
    if k<=1:
        return False
    for i in range(2, int(k**0.5)+1):
        if k%i==0:
            return False
    return True
def find_primes_less_than_n(n):
    if n<=2:
        print(f"Khong co so nguyen to nao nho hon{n}.")
        return
    prime_numbers=[]
    for i in range(2, n):
        if is_prime(i):
            prime_numbers.append(i)
    print(f"Cac so nguyen to nho hon {n} la:")
    print(prime_numbers)
    return prime_numbers

