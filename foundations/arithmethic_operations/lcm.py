from foundations.arithmethic_operations.gcd import gcd

def lcm(a, b):
    """Return the least common multiple of a and b."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)

print(lcm(12, 15))  # Example usage, should output 60