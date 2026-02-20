def prime(n):
    factor_count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            factor_count += 1
    return factor_count == 2

num = int(input())
print("Prime" if prime(num) else "Not Prime")
