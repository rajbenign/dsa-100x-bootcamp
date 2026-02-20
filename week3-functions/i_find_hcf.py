def hcf(n, m):
    for i in range(min(n, m), 0, -1):
        if n % i == 0 and m % i == 0:
            return i

num1, num2 = map(int, input().split())
print(hcf(num1, num2))
