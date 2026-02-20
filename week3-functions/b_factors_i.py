def print_factors(n):
	for i in range(1, n + 1):
		if n % i == 0:
		    print(i, end=" ")

num = int(input())
print_factors(num)
