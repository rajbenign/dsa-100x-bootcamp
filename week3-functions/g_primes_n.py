def prime(n):
    factor_count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            factor_count += 1
    return factor_count == 2
        
def print_primes(n):
    for i in range(2, n + 1):
        if prime(i): print(i, end=" ")

num = int(input())
print_primes(num)
