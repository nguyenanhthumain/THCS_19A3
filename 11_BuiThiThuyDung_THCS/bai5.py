import math
def calculate_sums(n):
    print(f"\n===Tinh toan cac tong/tich voi n={n}===")
    S1=n*(n+1)//2
    print(f"S1 (1+...+n)={S1}")
    if n>=2:
        S2=match.factorial(n-1)
    else:
        S2=1
    print(f"S2 (1*...*(n-1))={S2}")
    S3=0.0
    for i in range(1,n+1):
        term=((-1)**(i+1))/i
        S3+=term
    print(f"S3 (Chuoi Harmonic luan phien n so hang)={S3:.6f}")
    S4=0.0
    for k in range(n+1):
        term=k/(k+2)
        S4+=term
    print(f"S4 (Tong Sum_{{k=0}}^{{n}}k/(k+2))={S4:.6f}")
    