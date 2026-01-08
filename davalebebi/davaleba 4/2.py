def gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


tests = [(1000, 400), (10000, 17), (36, 60), (81, 27), (17, 19)]
for a, b in tests:
    print(f"GCD of {a} and {b} is {gcd(a, b)}.")
