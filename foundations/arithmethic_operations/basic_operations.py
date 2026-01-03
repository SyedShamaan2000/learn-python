def add(a, b):
    """Return the sum of a and b."""
    return a + b

def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    return a * b

def divide(a, b):
    """Return the quotient of a and b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def modulus(a, b):
    """Return the modulus of a and b."""
    return a % b

def exponentiate(a, b):
    """Return a raised to the power of b."""
    return a ** b

def floor_divide(a, b):
    """Return the floor division of a by b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot perform floor division by zero.")
    return a // b

def negate(a):
    """Return the negation of a."""
    return -a

def absolute(a):
    """Return the absolute value of a."""
    return abs(a)

def increment(a):
    """Return a incremented by 1."""
    return a + 1

def decrement(a):
    """Return a decremented by 1."""
    return a - 1

def average(a, b):
    """Return the average of a and b."""
    return (a + b) / 2

def square(a):
    """Return the square of a."""
    return a * a

def cube(a):
    """Return the cube of a."""
    return a * a * a

def sqrt(a):
    """Return the square root of a. Raises ValueError if a is negative."""
    if a < 0:
        raise ValueError("Cannot compute square root of a negative number.")
    return a ** 0.5