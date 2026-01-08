def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


nums = [1, 2, 3, 4, 5, 9, 11, 15, 17, 19, 21, 97, 100]
for x in nums:
    print(f"{x} -> {is_prime(x)}")
