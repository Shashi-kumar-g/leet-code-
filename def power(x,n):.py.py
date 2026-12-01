def power(x, n):
    if n == 0:
        return 1

    if n < 0:
        return 1 / power(x, -n)

    if n % 2 == 0:
        return power(x, n // 2) * power(x, n // 2)

    else:
        return x * power(x, n - 1)


x, n = 2, -3
print(power(x, n))
