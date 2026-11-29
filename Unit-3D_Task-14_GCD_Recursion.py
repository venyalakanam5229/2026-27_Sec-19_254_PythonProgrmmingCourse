def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)
x, y = 55, 31
print("GCD:", gcd(x, y))
