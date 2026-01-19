#!/usr/bin/python3

def minOperations(n):
    """
    Calculates the fewest number of operations needed to result in
    exactly n H characters in the file.
    """
    # If n is 1 or less, it is impossible to achieve or already there.
    if n <= 1:
        return 0

    operations = 0
    factor = 2

    # We use prime factorization logic
    while n > 1:
        # Check if 'factor' is a divisor of n
        while n % factor == 0:
            # If it divides evenly, add the factor to operations
            operations += factor
            # Divide n by the factor to move to the next part
            n //= factor
        # Increment the factor to check the next possible divisor
        factor += 1

    return operations