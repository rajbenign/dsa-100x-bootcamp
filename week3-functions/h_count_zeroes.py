def zeroes(n):
    if n == 0: return 1
    result = 0
    while n > 0:
        if n % 10 == 0: result += 1
        n //= 10
    return result

num = int(input())
print(zeroes(num))
