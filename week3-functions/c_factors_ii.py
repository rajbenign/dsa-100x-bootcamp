def print_factors(n):
    for i in range(n, 0, -1):
        if n % i == 0:
            print(i, end=" ")

num = int(input())
print_factors(num)
