def gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    return (a * b) // gcd(a, b)


tests = [(1000, 400), (500, 50), (12, 18), (17, 19), (21, 6)]
for a, b in tests:
    print(f"LCM of {a} and {b} is {lcm(a, b)}.")
